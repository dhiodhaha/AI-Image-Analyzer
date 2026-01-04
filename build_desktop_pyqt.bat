@echo off
REM Windows batch file to build the PyQt6 desktop app

echo ================================================
echo Building Image Analyzer Desktop App (PyQt6)
echo ================================================
echo.

echo Step 1: Installing dependencies...
pip install -r requirements_pyqt6.txt

echo.
echo Step 2: Building executable with PyInstaller...
python build_desktop_pyqt.py

echo.
echo ================================================
echo Build Complete!
echo ================================================
echo.
echo Your executable is in: dist\ImageAnalyzer.exe
echo.
echo Note: The first run will download the AI model (~500MB)
echo       Make sure you have internet connection.
echo.
pause
