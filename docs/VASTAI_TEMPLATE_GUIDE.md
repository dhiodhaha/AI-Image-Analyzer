# Vast.ai Template & Setup Guide

## Recommended Template

### Option 1: PyTorch Official (Recommended)
- **Template Name**: `pytorch/pytorch:2.1.0-cuda11.8-cudnn8-runtime`
- **Why**: Official PyTorch image, pre-configured, reliable
- **Pros**: Everything pre-installed, just add transformers
- **Cons**: Slightly larger image

### Option 2: RunPod PyTorch
- **Template Name**: `runpod/pytorch:2.1.0-py3.10-cuda11.8.0-devel`
- **Why**: Optimized for ML workloads
- **Pros**: Fast, well-maintained
- **Cons**: May need minor tweaks

### Option 3: Minimal Ubuntu + Manual Setup
- **Template Name**: `nvidia/cuda:11.8.0-cudnn8-runtime-ubuntu22.04`
- **Why**: Full control, smallest base
- **Pros**: Cheapest, most control
- **Cons**: Requires manual Python/PyTorch install

---

## Step-by-Step: Vast.ai Setup

### 1. Go to Vast.ai
https://vast.ai/console/create/

### 2. Select Template

**Recommended Settings:**
```
Template: pytorch/pytorch:2.1.0-cuda11.8-cudnn8-runtime
OR just select: "PyTorch" from the dropdown
```

### 3. Select GPU

**Filter by:**
- **GPU**: RTX 4090 (fastest) or RTX 4080 (good value)
- **VRAM**: 16GB minimum
- **Disk Space**: 50GB minimum
- **Bandwidth**: 100+ Mbps upload (for downloading results)

**Sort by**: $/hr (lowest first)

**Expected cost**: $0.30-0.60/hour

### 4. Launch Instance

Click "Rent" → Wait for instance to start (~2 minutes)

### 5. Get SSH Connection Details

Vast.ai will show:
```
ssh -p 12345 root@1.2.3.4 -L 8080:localhost:8080
```

---

## Initial Setup Commands

### Connect via SSH
```bash
ssh -p [PORT] root@[IP_ADDRESS]
```

### Setup Python Environment (if using PyTorch template)
```bash
# Update pip
pip install --upgrade pip

# Install required packages
pip install transformers pillow tqdm

# Verify GPU
python3 << EOF
import torch
print(f"CUDA Available: {torch.cuda.is_available()}")
print(f"GPU Name: {torch.cuda.get_device_name(0)}")
print(f"VRAM: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
EOF
```

### Setup Python Environment (if using minimal Ubuntu)
```bash
# Install Python and pip
apt update
apt install -y python3 python3-pip unzip

# Install PyTorch with CUDA
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# Install other dependencies
pip3 install transformers pillow tqdm

# Verify
python3 -c "import torch; print(torch.cuda.is_available())"
```

---

## Upload Files to Vast.ai

### From your local machine:

```bash
# Upload frames (large file, takes time)
scp -P [PORT] frames_resized.zip root@[IP]:/workspace/

# Upload analysis script
scp -P [PORT] analyze_optimized.py root@[IP]:/workspace/

# Optional: Upload visualization script
scp -P [PORT] visualize_analysis.py root@[IP]:/workspace/
```

### On vast.ai instance:
```bash
cd /workspace
unzip frames_resized.zip
ls frames_resized/  # Should show 976 frames
```

---

## Run Analysis

```bash
cd /workspace

# Run with nohup to prevent disconnection issues
nohup python3 analyze_optimized.py frames_resized analysis_results.csv > analysis.log 2>&1 &

# Monitor progress
tail -f analysis.log

# Or run in foreground to see progress
python3 analyze_optimized.py frames_resized analysis_results.csv
```

---

## Monitor & Download

### Check progress:
```bash
# See how many processed
wc -l analysis_results.csv

# View last few entries
tail analysis_results.csv

# Check log
tail analysis.log
```

### Download results:
```bash
# From your local machine
scp -P [PORT] root@[IP]:/workspace/analysis_results.csv ./

# Download log too
scp -P [PORT] root@[IP]:/workspace/analysis.log ./
```

---

## Troubleshooting

### "CUDA out of memory"
```bash
# Check VRAM usage
nvidia-smi

# If needed, use smaller model or batch size
# (Your setup should be fine with 16GB)
```

### "pip: command not found"
```bash
# Install pip
apt update && apt install -y python3-pip

# Or use pip3
pip3 install transformers
```

### "torch not found" or "No CUDA"
```bash
# Reinstall PyTorch with CUDA
pip3 uninstall torch torchvision
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

### Connection dropped during analysis
```bash
# Use screen or tmux
apt install -y screen
screen -S analysis
python3 analyze_optimized.py frames_resized analysis_results.csv

# Detach: Ctrl+A, then D
# Reattach: screen -r analysis
```

---

## Cost Optimization

### Before Starting:
1. ✅ Test locally with `test_sample_local.py 5`
2. ✅ Verify frames are uploaded correctly
3. ✅ Check GPU is detected: `nvidia-smi`

### During Analysis:
- Use `screen` or `tmux` to prevent disconnection
- Monitor progress every 30 minutes
- Don't leave idle!

### After Completion:
1. Download CSV immediately
2. Verify file is complete: `wc -l analysis_results.csv` should be 977 (976 frames + header)
3. Stop instance RIGHT AWAY to avoid extra charges

---

## Alternative: One-Line Setup Script

Save this as `setup.sh` and upload it:

```bash
#!/bin/bash
# Quick setup for vast.ai

echo "🚀 Setting up environment..."

# Install dependencies
pip install --upgrade pip
pip install transformers pillow tqdm

# Verify GPU
python3 << EOF
import torch
print(f"✅ CUDA: {torch.cuda.is_available()}")
print(f"✅ GPU: {torch.cuda.get_device_name(0)}")
EOF

echo "✅ Setup complete! Ready to analyze."
echo "Run: python3 analyze_optimized.py frames_resized analysis_results.csv"
```

Run it:
```bash
chmod +x setup.sh
./setup.sh
```

---

## Template Comparison

| Template | Setup Time | Reliability | Speed | Cost |
|----------|------------|-------------|-------|------|
| PyTorch Official | 2 min | ⭐⭐⭐⭐⭐ | Fast | Medium |
| RunPod PyTorch | 3 min | ⭐⭐⭐⭐ | Fast | Medium |
| Minimal Ubuntu | 10 min | ⭐⭐⭐ | Fast | Low |

**Recommendation**: Use `pytorch/pytorch:2.1.0-cuda11.8-cudnn8-runtime`

---

## Quick Reference Card

```
1. Template: pytorch/pytorch:2.1.0-cuda11.8-cudnn8-runtime
2. GPU: RTX 4090 (16GB VRAM, 50GB disk)
3. Setup: pip install transformers pillow tqdm
4. Upload: scp -P [PORT] frames_resized.zip analyze_optimized.py root@[IP]:/workspace/
5. Run: python3 analyze_optimized.py frames_resized analysis_results.csv
6. Download: scp -P [PORT] root@[IP]:/workspace/analysis_results.csv ./
7. STOP INSTANCE!
```

**Total time**: ~2.5 hours
**Total cost**: ~$1.20

---

Ready to deploy? Follow these steps and you'll be analyzing in minutes! 🚀
