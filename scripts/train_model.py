#!/usr/bin/env python3
"""Entraine un modele YOLOv8 sur un jeu de donnees EDP (format Ultralytics).

Le dataset doit suivre la structure Ultralytics (images/ + labels/ + data.yaml).
Exemple :
    python scripts/train_model.py --data data/datasets/edp/data.yaml --epochs 100
"""
import argparse

from ultralytics import YOLO


def main() -> None:
    parser = argparse.ArgumentParser(description="Entrainement d'un modele EDP.")
    parser.add_argument("--data", default="data/datasets/edp/data.yaml",
                        help="Fichier data.yaml du jeu de donnees.")
    parser.add_argument("--base", default="yolov8n.pt",
                        help="Modele de base a affiner.")
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--name", default="edp", help="Nom de l'experience.")
    args = parser.parse_args()

    model = YOLO(args.base)
    model.train(data=args.data, epochs=args.epochs, imgsz=args.imgsz, name=args.name)
    print("Entrainement termine. Poids dans runs/detect/%s/weights/best.pt" % args.name)


if __name__ == "__main__":
    main()
