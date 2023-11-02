# Journal des modifications

Toutes les evolutions notables du projet sont consignees dans ce fichier.

## [1.0.0] - 2023-11-03
### Ajoute
- Pipeline complet de comptage d'EDP (detection YOLOv8, suivi ByteTrack,
  comptage au franchissement d'une ligne).
- Enregistrement horodate des passages et agregation par periode (CSV).
- Configuration par fichier YAML et interface en ligne de commande.
- Scripts d'entrainement, d'export et de constitution de jeu de donnees.
- Procedure et service de deploiement sur Raspberry Pi 5.
- Tests unitaires du coeur logique (geometrie, comptage, stockage).
