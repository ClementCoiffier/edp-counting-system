# EDP Counting System

Système de **comptage d'Engins de Déplacement Personnel** (EDP : vélos, trottinettes, etc.) par **vision par ordinateur**. Une caméra filme une voie, un modèle **YOLOv8** détecte et suit les EDP, et le système **compte chaque passage** au franchissement d'une ligne virtuelle, puis enregistre des **statistiques horodatées**.

> Projet de recherche mené à **JUNIA / ISEN Bordeaux** (équipe de 5 apprentis ingénieurs). L'objectif : proposer une solution de comptage **économique** (< 300 €) et **simple à installer**, contrairement aux dispositifs enterrés (boucles électromagnétiques, tubes pneumatiques…) coûteux et intrusifs. Ce dépôt contient la partie logicielle, conçue pour tourner sur un **Raspberry Pi 5**.

---

## Sommaire

1. [Contexte](#contexte)
2. [Approche technique](#approche-technique)
3. [Architecture du code](#architecture-du-code)
4. [Installation](#installation)
5. [Utilisation](#utilisation)
6. [Configuration](#configuration)
7. [Entraînement d'un modèle EDP](#entraînement-dun-modèle-edp)
8. [Déploiement sur Raspberry Pi 5](#déploiement-sur-raspberry-pi-5)
9. [Tests](#tests)
10. [Structure du dépôt](#structure-du-dépôt)

---

## Contexte

Depuis la crise sanitaire et la hausse du prix des carburants, les EDP (vélos, VAE, trottinettes, gyroroues, skateboards électriques…) se sont fortement démocratisés. Pour aménager des voies adaptées et sûres, les gestionnaires de voirie ont besoin de **données de fréquentation**. Or les solutions de comptage existantes (boucles électromagnétiques, capteurs piézoélectriques, tubes pneumatiques, Lidar…) sont **onéreuses**, demandent des **travaux d'infrastructure** et se prêtent mal aux EDP.

Après une étude comparative des technologies (Lidar ToF, magnétomètre, tubes pneumatiques, Bluetooth, piézoélectrique, caméra analytique…), l'équipe a retenu la **caméra couplée à un algorithme de vision** : non-intrusive, peu coûteuse, capable de distinguer les différents usagers de la route et de compter précisément les EDP.

## Approche technique

Le principe est un pipeline de vision en temps réel :

1. **Acquisition** — une caméra (PiCam ou webcam USB) fournit un flux vidéo.
2. **Détection** — un modèle **YOLOv8** (Ultralytics) détecte les objets et ne conserve que les classes d'EDP (par défaut `bicycle` et `motorcycle`).
3. **Suivi** — le tracker **ByteTrack** attribue un identifiant stable à chaque objet d'une image à l'autre.
4. **Comptage** — un compteur maison incrémente le total lorsqu'un objet suivi **franchit une ligne virtuelle** ; chaque identifiant n'est compté qu'une fois, et le **sens** de passage est enregistré.
5. **Stockage** — chaque passage est journalisé (horodatage, classe, sens) et **agrégé par période** (par défaut chaque heure) pour produire des statistiques.

## Architecture du code

```
 Caméra / vidéo
      │
      ▼
 detector.py        YOLOv8 détecte et suit  →  Track(id, classe, bbox)
      │
      ▼
 counter.py         LineCounter compte les franchissements de la ligne
      │             (logique géométrique pure → geometry.py)
      ▼
 storage.py         journalise chaque passage + agrège par période (CSV)
      │
      ▼
 visualization.py   superpose boîtes, ligne et compteurs à l'image
```

`pipeline.py` orchestre l'ensemble, `config.py` lit les paramètres depuis `config/default.yaml`, et `cli.py` expose l'outil en ligne de commande. La logique de comptage (`geometry.py`, `counter.py`) ne dépend d'aucune bibliothèque lourde, ce qui la rend rapide à **tester unitairement**.

## Installation

Prérequis : **Python 3.9+**.

```bash
git clone <url-du-dépôt> edp-counting-system
cd edp-counting-system
python3 -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

Un modèle YOLOv8 pré-entraîné (`yolov8n.pt`) est téléchargé automatiquement au premier lancement, ou placez votre propre modèle dans `models/`.

## Utilisation

Comptage sur un fichier vidéo :

```bash
python scripts/run_count.py --source data/videos/3bikes.mp4
```

Comptage en direct sur la caméra :

```bash
python scripts/run_count.py --source 0
```

Sans affichage (fonctionnement sans écran, ex. sur Raspberry Pi) :

```bash
python scripts/run_count.py --source 0 --no-view
```

Options principales : `--config` (fichier YAML), `--source` (vidéo ou index caméra), `--model` (modèle YOLOv8), `--no-view` (désactive la fenêtre). Appuyez sur `q` pour quitter la fenêtre de visualisation.

Les résultats sont écrits dans `output/events.csv` (un passage par ligne) et `output/summary.csv` (comptages agrégés par période).

## Configuration

Tout se règle dans `config/default.yaml` : source vidéo, modèle, seuil de confiance, **classes cibles**, **position de la ligne de comptage**, redimensionnement, saut d'images, période d'agrégation et options d'affichage. Par exemple, pour ne compter que les vélos, mettez `target_classes: [1]` ; pour déplacer la ligne, ajustez `counting_line.start` / `counting_line.end`.

## Entraînement d'un modèle EDP

Les modèles COCO reconnaissent déjà `bicycle` et `motorcycle`, mais un modèle **spécialisé** améliore la détection des EDP dans les conditions réelles. Préparez un jeu de données au format Ultralytics (images + labels + `data.yaml`), puis :

```bash
# 1. Extraire des images de vos vidéos pour les annoter
python scripts/record_dataset.py --source data/videos/bike.mp4 --every 15

# 2. Entraîner (après annotation du dataset)
python scripts/train_model.py --data data/datasets/edp/data.yaml --epochs 100

# 3. Le meilleur modèle est produit dans runs/detect/edp/weights/best.pt
```

## Déploiement sur Raspberry Pi 5

Le système est prévu pour un **Raspberry Pi 5** + caméra, formant un dispositif autonome et bon marché. Sur CPU ARM, exportez le modèle au format **NCNN** pour de meilleures performances :

```bash
python scripts/export_model.py --model models/best.pt --format ncnn
```

Un service **systemd** (`deployment/edp-counter.service`) permet de lancer le comptage automatiquement au démarrage. Voir `deployment/raspberry_pi.md` pour la procédure complète.

## Tests

Le cœur logique (géométrie, comptage, stockage) est couvert par des tests unitaires rapides, sans dépendance à YOLO/torch :

```bash
pip install pytest
PYTHONPATH=src pytest -q
```

## Structure du dépôt

```
edp-counting-system/
├── config/default.yaml          # paramètres (source, modèle, ligne, classes…)
├── src/edp_counter/             # package principal
│   ├── geometry.py              # primitives de franchissement de ligne
│   ├── counter.py               # comptage des passages (LineCounter)
│   ├── detector.py              # détection + suivi YOLOv8 / ByteTrack
│   ├── pipeline.py              # orchestration du traitement vidéo
│   ├── storage.py               # journalisation + agrégation CSV
│   ├── visualization.py         # affichage (boîtes, ligne, compteurs)
│   ├── config.py / cli.py / fps.py
│   └── __main__.py
├── scripts/                     # run_count, train_model, export_model, record_dataset
├── deployment/                  # Raspberry Pi : notes, service systemd, install.sh
├── experiments/                 # prototypes initiaux (archive)
├── tests/                       # tests unitaires du cœur logique
├── docs/                        # architecture & utilisation
├── data/  models/  output/      # données lourdes et sorties (exclues du dépôt)
├── requirements.txt / pyproject.toml / LICENSE
└── README.md
```

---

*Projet de recherche EDP — JUNIA / ISEN Bordeaux (2023). Partie logicielle de Clément Coiffier.*
