#!/usr/bin/env python3
"""Build script for creating Windows executable - PyQt6 version."""

import PyInstaller.__main__
import sys

# PyInstaller configuration for PyQt6
PyInstaller.__main__.run([
    'desktop_app_pyqt.py',               # Main script
    '--name=ImageAnalyzer',              # Output name
    '--onefile',                         # Single executable
    '--windowed',                        # No console window (GUI only)
    '--icon=NONE',                       # Add your .ico file here if you have one
    '--add-data=analyzer_engine.py:.',  # Include analyzer engine
    '--hidden-import=PyQt6',
    '--hidden-import=PIL._tkinter_finder',
    '--hidden-import=transformers',
    '--hidden-import=torch',
    '--collect-all=PyQt6',
    '--collect-all=transformers',
    '--collect-all=torch',
    '--noconfirm',                       # Overwrite without asking
])

print("\n✅ Build complete! Check 'dist/ImageAnalyzer.exe'")
