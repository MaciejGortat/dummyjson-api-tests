#!/usr/bin/env bash
set -e

echo "=========================================="
echo "1. Install system dependencies"
echo "=========================================="
sudo apt-get update
sudo apt-get install -y python3-venv python3-pip

echo "=========================================="
echo "2. Create venv"
echo "=========================================="
python3 -m venv .venv

echo "=========================================="
echo "3. Install project dependencies"
echo "=========================================="
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -e .

echo "=========================================="
echo "Setup complete! Run this command to activate venv:"
echo "source .venv/bin/activate"
echo "=========================================="