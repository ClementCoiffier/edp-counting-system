# Architecture

Le traitement est organise en un pipeline lineaire, chaque etape etant isolee
dans un module dedie du package `edp_counter` :

```
 Camera / video
      |
      v
 [ detector.py ]  YOLOv8 detecte et suit les objets  -> Track(id, classe, bbox)
      |
      v
 [ counter.py ]   LineCounter compte les franchissements de la ligne
      |                (logique geometrique pure : geometry.py)
      v
 [ storage.py ]   journalise chaque passage + agrege par periode (CSV)
      |
      v
 [ visualization.py ]  superpose boites, ligne et compteurs a l'image
```

`pipeline.py` orchestre l'ensemble et `config.py` lit les parametres depuis
`config/default.yaml`. La logique de comptage (`geometry.py`, `counter.py`) ne
depend d'aucune bibliotheque lourde, ce qui la rend rapide a tester.
