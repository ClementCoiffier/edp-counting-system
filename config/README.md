# Configuration

Le fichier `default.yaml` regroupe tous les parametres du systeme. Copiez-le
pour creer vos propres profils (ex. `config/rue_jean-jaures.yaml`) et passez-le
au programme avec `--config`.

Parametres cles :
- `source` : `0` pour la webcam, ou le chemin d'une video ;
- `detection.target_classes` : classes COCO comptees (1 = velo, 3 = moto) ;
- `counting_line` : les deux extremites de la ligne de comptage (en pixels) ;
- `storage.sampling_minutes` : periode d'agregation des statistiques.
