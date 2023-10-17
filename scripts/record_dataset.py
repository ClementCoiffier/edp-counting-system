#!/usr/bin/env python3
"""Extrait des images d'une video pour constituer un jeu de donnees a annoter.

Exemple :
    python scripts/record_dataset.py --source data/videos/bike.mp4 --every 15
"""
import argparse
import os

import cv2


def main() -> None:
    parser = argparse.ArgumentParser(description="Extraction d'images pour dataset.")
    parser.add_argument("--source", required=True, help="Video ou index camera.")
    parser.add_argument("--out", default="data/frames", help="Dossier de sortie.")
    parser.add_argument("--every", type=int, default=15,
                        help="Enregistre 1 image sur N.")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    src = int(args.source) if args.source.isdigit() else args.source
    cap = cv2.VideoCapture(src)
    index = saved = 0
    while cap.isOpened():
        ok, frame = cap.read()
        if not ok:
            break
        if index % args.every == 0:
            cv2.imwrite(os.path.join(args.out, f"frame_{saved:05d}.jpg"), frame)
            saved += 1
        index += 1
    cap.release()
    print(f"{saved} images enregistrees dans {args.out}")


if __name__ == "__main__":
    main()
