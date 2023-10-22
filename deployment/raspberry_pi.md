# Deploiement sur Raspberry Pi 5

Le systeme est concu pour tourner sur un **Raspberry Pi 5** equipe d'une camera
(module PiCam ou webcam USB), afin d'obtenir un dispositif de comptage
autonome et peu couteux, conformement au cahier des charges du projet
(solution < 300 EUR).

## 1. Systeme

```bash
sudo apt update && sudo apt full-upgrade -y
sudo apt install -y python3-venv python3-pip libatlas-base-dev
```

## 2. Installation du projet

```bash
git clone <url-du-depot> edp-counting-system
cd edp-counting-system
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## 3. Modele optimise

Sur CPU ARM, le format **NCNN** est nettement plus rapide que le `.pt` :

```bash
python scripts/export_model.py --model models/best.pt --format ncnn
```

Renseignez ensuite le modele exporte dans `config/default.yaml`.

## 4. Lancement

```bash
python scripts/run_count.py --source 0 --no-view
```

`--no-view` desactive l'affichage (indispensable en fonctionnement sans ecran).

## 5. Demarrage automatique

Voir `deployment/edp-counter.service` pour un service systemd qui lance le
comptage au demarrage du Raspberry Pi.
