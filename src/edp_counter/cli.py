"""Interface en ligne de commande du systeme de comptage d'EDP."""
from __future__ import annotations

import argparse
from typing import Optional, Sequence

from .config import Config
from .pipeline import CountingPipeline


def _coerce_source(source: Optional[str]):
    """Convertit '0' en entier (index camera) tout en gardant les chemins."""
    if source is None:
        return None
    return int(source) if str(source).isdigit() else source


def main(argv: Optional[Sequence[str]] = None) -> None:
    parser = argparse.ArgumentParser(
        description="Systeme de comptage d'EDP par vision (YOLOv8 + OpenCV)."
    )
    parser.add_argument("--config", default="config/default.yaml",
                        help="Chemin du fichier de configuration YAML.")
    parser.add_argument("--source", default=None,
                        help="Fichier video ou index de camera (ecrase la config).")
    parser.add_argument("--model", default=None,
                        help="Chemin du modele YOLOv8 (ecrase la config).")
    parser.add_argument("--no-view", action="store_true",
                        help="Desactive la fenetre de visualisation.")
    args = parser.parse_args(argv)

    cfg = Config.load(args.config)
    if args.model:
        cfg.raw["model"] = args.model
    if args.no_view:
        cfg.raw.setdefault("display", {})["view"] = False

    pipeline = CountingPipeline(cfg)
    counter = pipeline.run(_coerce_source(args.source))
    print(f"Comptage termine : total={counter.total} "
          f"(sens+={counter.up}, sens-={counter.down})")


if __name__ == "__main__":
    main()
