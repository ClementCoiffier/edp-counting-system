# Demonstration sous Windows

Ce guide permet de lancer une demonstration du comptage d'EDP sur les videos de
test fournies, sans configuration manuelle.

## Prerequis
- **Windows 10/11**
- **Python 3.9+** installe depuis [python.org](https://www.python.org/downloads/)
  (cocher **"Add Python to PATH"** pendant l'installation).
- Une **connexion Internet** au premier lancement (telechargement automatique
  des dependances et du modele YOLOv8).

## Lancement
1. Double-cliquez sur **`demo.bat`**.
2. Au premier lancement, l'environnement Python et les dependances s'installent
   automatiquement (quelques minutes).
3. Un menu liste les videos de test. Tapez le **numero** de la video a analyser.
4. Une fenetre s'ouvre : les EDP detectes sont encadres, la **ligne de comptage**
   s'affiche et le **total** se met a jour au fil des passages.
5. Appuyez sur **Q** dans la fenetre pour arreter.

## Videos de test
- **`data/videos/Travers/`** : passage lateral (ligne de comptage **verticale**,
  profil `config/demo_travers.yaml`).
- **`data/videos/Face/`** : EDP venant vers la camera (ligne **horizontale**,
  profil `config/demo_face.yaml`).

Le lanceur choisit automatiquement le bon profil selon la categorie de la video.

## Resultats
Chaque passage est enregistre dans **`output/events.csv`** et les comptages
agreges dans **`output/summary.csv`**.

> Ces videos de demonstration sont volumineuses et donc **exclues du depot git**
> (voir `.gitignore`). Elles servent uniquement aux tests en local.
