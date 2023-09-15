"""Chargement de la configuration YAML du systeme de comptage."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import yaml


@dataclass
class Config:
    """Enveloppe legere autour du dictionnaire de configuration."""

    raw: dict

    @classmethod
    def load(cls, path: str) -> "Config":
        with open(path, "r", encoding="utf-8") as f:
            return cls(yaml.safe_load(f) or {})

    def get(self, *keys: str, default: Any = None) -> Any:
        """Acces imbrique securise : ``cfg.get("detection", "confidence")``."""
        node: Any = self.raw
        for key in keys:
            if not isinstance(node, dict) or key not in node:
                return default
            node = node[key]
        return node
