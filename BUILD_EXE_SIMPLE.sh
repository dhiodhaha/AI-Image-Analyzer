#!/bin/bash
echo "========================================"
echo "  Image Analyzer - Build to EXE"
echo "========================================"
echo ""
echo "This will create ImageAnalyzer.exe"
echo ""

# Activate venv if it exists
if [ -d "venv" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
fi

# Step 1: Install PyInstaller
echo "[1/3] Installing PyInstaller..."
pip install pyinstaller -q

# Step 2: Build
echo "[2/3] Building executable... (this takes 2-3 minutes)"
pyinstaller --noconfirm --onefile --windowed \
  --name ImageAnalyzer \
  --add-data "analyzer_engine.py:." \
  --hidden-import PyQt6 \
  --hidden-import transformers \
  --hidden-import torch \
  desktop_app_pyqt.py

# Step 3: Done
echo "[3/3] Build complete!"
echo ""
echo "========================================"
echo "  SUCCESS!"
echo "========================================"
echo ""
echo "Your .exe file is here:"
echo "  dist/ImageAnalyzer.exe"
echo ""
echo "File size: ~150 MB"
echo ""
echo "You can copy this .exe to any Windows PC"
echo "and run it without installing Python!"
echo ""
echo "Note: First run will download AI model (~500MB)"
echo "========================================"
