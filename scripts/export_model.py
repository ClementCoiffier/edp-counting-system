#!/usr/bin/env python3
"""Exporte un modele YOLOv8 pour le deploiement embarque (Raspberry Pi).

Le format NCNN est recommande sur Raspberry Pi 5 (CPU ARM) pour de meilleures
performances. Exemple :
    python scripts/export_model.py --model models/best.pt --format ncnn
"""
import argparse

from ultralytics import YOLO


def main() -> None:
    parser = argparse.ArgumentParser(description="Export d'un modele YOLOv8.")
    parser.add_argument("--model", required=True, help="Chemin du modele .pt.")
    parser.add_argument("--format", default="ncnn",
                        choices=["onnx", "ncnn", "openvino", "engine"])
    args = parser.parse_args()

    YOLO(args.model).export(format=args.format)
    print(f"Modele exporte au format {args.format}.")


if __name__ == "__main__":
    main()
