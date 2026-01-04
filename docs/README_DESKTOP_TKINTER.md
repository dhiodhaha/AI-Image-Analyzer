# Image Analyzer - Desktop App

Windows desktop application for AI-powered single image analysis using Moondream2 model.

## Features

- **Single Image Analysis**: Load and analyze one image at a time
- **AI-Powered**: Uses Moondream2 vision model for analysis
- **GPU Support**: Automatically uses NVIDIA GPU if available, falls back to CPU
- **5 Analysis Points**:
  1. Camera Angle (eye level, low angle, high angle, bird's eye)
  2. Shot Size (close-up, medium shot, wide shot)
  3. Lighting quality
  4. Mood/atmosphere
  5. Generated prompt for image recreation
  6. Transformation prompt for pose matching
- **Export Options**: Copy to clipboard or export to CSV
- **Native Windows UI**: Clean Tkinter interface

## Installation & Usage

### Option 1: Run from Source (Development)

**Requirements:**
- Python 3.8+
- NVIDIA GPU with CUDA (optional, but recommended)

**Steps:**

1. Install dependencies:
```bash
pip install -r requirements_desktop.txt
```

2. Run the app:
```bash
python desktop_app.py
```

### Option 2: Build Windows Executable

**On Windows:**

1. Double-click `build_desktop.bat`
   - This will install dependencies and build the `.exe`

2. Find your executable in `dist/ImageAnalyzer.exe`

3. Copy `ImageAnalyzer.exe` to any location and run it

**Manual build:**
```bash
pip install -r requirements_desktop.txt
python build_desktop.py
```

## First Run

On the first run, the app will:
1. Download the Moondream2 model (~500MB) from HuggingFace
2. Cache it locally (typically in `~/.cache/huggingface/`)
3. Load the model into memory

This happens automatically. Wait for "Ready!" status.

## How to Use

1. **Launch** the application
2. **Wait** for "Ready!" status (model loading)
3. **Click** "📁 Select Image" to choose your image
4. **Click** "🔍 Analyze" to start analysis
5. **Review** results in the right panel
6. **Copy** results to clipboard or **Export** to CSV

## GPU Support

The app automatically detects CUDA-capable GPUs:

- **With NVIDIA GPU**: Fast analysis (~5-10 seconds per image)
- **CPU Only**: Slower analysis (~30-60 seconds per image)

Status bar shows which device is being used.

## Supported Image Formats

- JPEG/JPG
- PNG
- BMP
- GIF

## Output Fields

| Field | Description |
|-------|-------------|
| Camera Angle | Eye level / Low angle / High angle / Bird's eye |
| Shot Size | Close-up / Medium shot / Wide shot |
| Lighting | Description of lighting quality |
| Mood | Atmosphere/feeling of the scene |
| Generated Prompt | Full description for image recreation |
| Transformation Prompt | Instructions to match the pose/angle |

## Troubleshooting

### "Failed to load AI model"
- Check internet connection (first run needs to download model)
- Ensure you have ~2GB free disk space
- Try running as administrator

### "Analysis is slow"
- GPU not detected - check NVIDIA drivers
- CPU mode is normal but slower
- Close other GPU-heavy applications

### "Out of memory"
- Close other applications
- Reduce your expectations if using CPU only
- Consider using a smaller image

## Building for Distribution

To create a standalone executable:

```bash
# Install PyInstaller
pip install pyinstaller

# Build (creates dist/ImageAnalyzer.exe)
python build_desktop.py
```

**Note**: The `.exe` will be ~100MB but still needs to download the model on first run.

To bundle the model (creates ~600MB executable):
1. Run the app once to download the model
2. Find the model cache: `%USERPROFILE%\.cache\huggingface\hub\`
3. Modify `build_desktop.py` to include `--add-data` for the model folder

## Architecture

```
desktop_app.py          - Main GUI application (Tkinter)
analyzer_engine.py      - Analysis backend (Moondream2)
requirements_desktop.txt - Dependencies
build_desktop.py        - PyInstaller build script
build_desktop.bat       - Windows build automation
```

## Performance

| Hardware | Analysis Time |
|----------|---------------|
| RTX 4090 | ~2-3 seconds |
| RTX 4060 Ti | ~5-10 seconds |
| GTX 1660 | ~15-20 seconds |
| CPU (i7-12700K) | ~45-60 seconds |

## License

Based on the Moondream2 model by vikhyatk.
- Model: https://huggingface.co/vikhyatk/moondream2
- Model revision: 2024-08-26

## Credits

- **AI Model**: Moondream2 by vikhyatk
- **Framework**: Transformers (HuggingFace)
- **GUI**: Python Tkinter
- **Packaging**: PyInstaller
