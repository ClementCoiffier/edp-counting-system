"""Interface en ligne de commande (version initiale)."""
from __future__ import annotations

import argparse
from typing import Optional, Sequence

from .config import Config
from .pipeline import CountingPipeline


def main(argv: Optional[Sequence[str]] = None) -> None:
    parser = argparse.ArgumentParser(description="Comptage d'EDP par vision.")
    parser.add_argument("--config", default="config/default.yaml")
    parser.add_argument("--source", default=None)
    args = parser.parse_args(argv)
    cfg = Config.load(args.config)
    source = int(args.source) if args.source and args.source.isdigit() else args.source
    counter = CountingPipeline(cfg).run(source)
    print(f"Comptage termine : total={counter.total}")


if __name__ == "__main__":
    main()
