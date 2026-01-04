# AI Image Analyzer - Desktop App

A professional Windows desktop application for AI-powered image analysis using the Moondream2 vision model. Analyze camera angles, shot sizes, lighting, mood, and generate detailed prompts for image recreation.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![PyQt6](https://img.shields.io/badge/PyQt6-6.4+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

- **🎨 Modern UI**: Professional PyQt6 interface with polished design
- **🤖 AI-Powered Analysis**: Uses Moondream2 vision model
- **⚡ GPU Accelerated**: CUDA support for fast analysis
- **📊 Comprehensive Analysis**:
  - Camera angle detection (eye level, low, high, bird's eye)
  - Shot size classification (close-up, medium, wide)
  - Lighting quality assessment
  - Mood/atmosphere detection
  - Generated prompts for image recreation
  - Transformation prompts for pose matching
- **💾 Export Options**: Copy to clipboard or export to CSV
- **🖼️ Image Preview**: High-quality image scaling and display
- **📦 Portable**: Build standalone .exe for distribution

## 🖼️ Screenshots

```
┌────────────────────────────────────────────────────────┐
│  AI Image Analyzer - Moondream2                   [_][□][X]│
├─────────────────┬──────────────────────────────────────┤
│ Image Preview   │  Analysis Results                    │
│                 │  Device: CUDA - RTX 4060 Ti          │
│  [Your Image]   │  Camera Angle: Eye level             │
│                 │  Shot Size: Medium shot              │
│  📁 Select      │  Lighting: Bright                    │
│  🔍 Analyze     │  Mood: Cheerful                      │
│                 │  Generated Prompt: [...]             │
│                 │  Transformation: [...]               │
│                 │  📋 Copy All  💾 Export CSV          │
└─────────────────┴──────────────────────────────────────┘
```

## 🚀 Quick Start

### Option 1: Run from Source (Fastest)

```bash
# Install dependencies
pip install -r requirements_pyqt6.txt

# Run the app
python desktop_app_pyqt.py
```

### Option 2: Build Portable .exe

**On Windows:**
```cmd
# Just double-click
BUILD_EXE_SIMPLE.bat
```

**Result:** `dist/ImageAnalyzer.exe` (~150MB standalone executable)

## 📋 Requirements

- Python 3.8+
- PyQt6 6.4+
- PyTorch 2.0+
- Transformers 4.30+
- Pillow 10.0+

**Optional but recommended:**
- NVIDIA GPU with CUDA support for faster analysis

## 💻 Installation

### Windows

```cmd
# Clone the repository
git clone https://github.com/yourusername/ai-image-analyzer.git
cd ai-image-analyzer

# Install dependencies
pip install -r requirements_pyqt6.txt

# Run the application
python desktop_app_pyqt.py
```

### Linux/WSL

```bash
# Clone the repository
git clone https://github.com/yourusername/ai-image-analyzer.git
cd ai-image-analyzer

# Install dependencies
pip install -r requirements_pyqt6.txt

# Run the application
python3 desktop_app_pyqt.py
```

## 📖 Usage

1. **Launch** the application
2. **Wait** for the model to load (10-30 seconds on first run)
3. **Click** "📁 Select Image" to choose your image
4. **Click** "🔍 Analyze" to start analysis
5. **Review** results in the right panel
6. **Copy** results to clipboard or **Export** to CSV

### First Run

On the first run, the app will:
- Download the Moondream2 model (~500MB) from HuggingFace
- Cache it locally for future use
- This is a one-time process

## ⚙️ Performance

| Hardware | Model Load | Analysis Time |
|----------|-----------|---------------|
| RTX 4090 | 10-15 sec | 2-3 sec |
| RTX 4060 Ti | 15-20 sec | 5-10 sec |
| GTX 1660 | 20-30 sec | 15-20 sec |
| CPU (Modern i7) | 30-60 sec | 45-60 sec |

## 🏗️ Building Executable

Create a standalone executable that works without Python installed:

### Automatic Build

```cmd
# Windows
BUILD_EXE_SIMPLE.bat

# Linux/WSL
./BUILD_EXE_SIMPLE.sh
```

### Manual Build

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name ImageAnalyzer desktop_app_pyqt.py
```

**Output:** `dist/ImageAnalyzer.exe`

## 📁 Project Structure

```
.
├── desktop_app_pyqt.py        # Main PyQt6 GUI application
├── analyzer_engine.py         # AI analysis backend
├── requirements_pyqt6.txt     # Python dependencies
├── BUILD_EXE_SIMPLE.bat       # Windows build script
├── BUILD_EXE_SIMPLE.sh        # Linux build script
├── build_desktop_pyqt.py      # PyInstaller configuration
├── docs/                      # Additional documentation
│   ├── COMPLETE_SYSTEM_SUMMARY.md
│   └── VASTAI_DEPLOYMENT_GUIDE.md
└── archive/                   # Legacy batch analysis scripts
    ├── batch_analysis/
    └── old_scripts/
```

## 🎯 Use Cases

- **Character Pose Generation**: Extract transformation prompts for consistent character generation
- **Scene Database**: Catalog and search images by camera angle, shot type, mood
- **Training Data**: Generate labeled datasets for text-to-image training
- **Cinematography Analysis**: Analyze shot composition and camera techniques
- **Content Organization**: Automatically tag and categorize image collections

## 🔧 Advanced Configuration

### Customize Analysis Questions

Edit `analyzer_engine.py` to modify the AI prompts:

```python
# Example: Change camera angle detection
results['angle'] = self.model.answer_question(
    enc_image,
    "Your custom question here",
    self.tokenizer
).strip()
```

### GPU/CPU Selection

The app automatically detects CUDA. To force CPU mode:

```python
# In analyzer_engine.py
self.device = "cpu"  # Force CPU
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Credits

- **AI Model**: [Moondream2](https://huggingface.co/vikhyatk/moondream2) by vikhyatk
- **Framework**: PyQt6 (Riverbank Computing)
- **Deep Learning**: PyTorch, Transformers (HuggingFace)

## 📚 Documentation

- [Quick Start Guide](QUICK_START_GUIDE.md) - Detailed getting started guide
- [PyQt6 README](README_PYQT6.md) - PyQt6-specific documentation
- [Desktop Quick Start](DESKTOP_QUICK_START.md) - Desktop app overview
- [Batch Analysis](archive/batch_analysis/) - Legacy batch processing scripts
- [VastAI Deployment](docs/VASTAI_DEPLOYMENT_GUIDE.md) - Cloud GPU deployment guide

## ❓ FAQ

**Q: Why does the first run take so long?**
A: The app downloads the Moondream2 model (~500MB) on first run. Subsequent runs are instant.

**Q: Can I run this without a GPU?**
A: Yes! The app works on CPU, but analysis will be slower (45-60 seconds vs 5-10 seconds).

**Q: How do I update the model?**
A: Delete the cache folder (`~/.cache/huggingface/`) and restart. The app will re-download.

**Q: Can I analyze multiple images at once?**
A: This desktop app is designed for single-image analysis. For batch processing, see the legacy scripts in `archive/batch_analysis/`.

**Q: Is this free to use?**
A: Yes! Both the app and Moondream2 model are free for personal and commercial use.

## 🐛 Troubleshooting

### "Failed to load platform plugin"
Install missing dependencies:
```bash
sudo apt-get install libxcb-xinerama0  # Linux only
```

### "CUDA not available"
- Check NVIDIA drivers: `nvidia-smi`
- Reinstall PyTorch with CUDA: `pip install torch --index-url https://download.pytorch.org/whl/cu118`

### "DLL load failed" (Windows)
- Install Visual C++ Redistributable: https://aka.ms/vs/17/release/vc_redist.x64.exe

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Made with ❤️ using PyQt6 and Moondream2**
