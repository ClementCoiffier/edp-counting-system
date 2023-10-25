#!/usr/bin/env bash
# Installation rapide sur Raspberry Pi (Debian/Raspbian).
set -euo pipefail

sudo apt update && sudo apt install -y python3-venv python3-pip libatlas-base-dev
python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
echo "Installation terminee. Activez l'environnement avec : source .venv/bin/activate"
