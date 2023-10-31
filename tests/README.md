# Tests

Tests unitaires du coeur logique (geometrie, comptage, stockage). Ils ne
dependent **pas** de YOLO/torch et s'executent donc en quelques millisecondes.

```bash
pip install pytest
PYTHONPATH=src pytest -q
```
