# Utilisation

## Comptage sur une video

```bash
python scripts/run_count.py --source data/videos/3bikes.mp4
```

## Comptage en direct sur la camera

```bash
python scripts/run_count.py --source 0
```

## Options principales

| Option        | Role                                              |
|---------------|---------------------------------------------------|
| `--config`    | Fichier de configuration YAML                     |
| `--source`    | Fichier video ou index camera                     |
| `--model`     | Modele YOLOv8 a utiliser                           |
| `--no-view`   | Desactive la fenetre (fonctionnement sans ecran)  |

Les resultats sont ecrits dans `output/events.csv` (chaque passage) et
`output/summary.csv` (comptages agreges par periode).

Reglez la position de la **ligne de comptage** et les **classes cibles** dans
`config/default.yaml`.
