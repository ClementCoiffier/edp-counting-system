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
