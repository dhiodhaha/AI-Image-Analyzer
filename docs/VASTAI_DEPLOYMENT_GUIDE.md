# Vast.ai Deployment Guide - Step by Step

## 🎯 Overview
- **Estimated Time:** 2-3 hours total
- **Estimated Cost:** $1-2 USD
- **Target GPU:** RTX 4090 (fastest) or RTX 3080 (cheapest)

---

## 📋 Prerequisites (Do This First Locally)

### Step 1: Resize Frames Locally (~5-10 minutes)
```bash
# In your project directory
python3 resize_frames.py

# This creates 'frames_resized' folder with 512x512 images
# Reduces upload size from ~500MB to ~50-80MB
```

### Step 2: Create Deployment Package (~2 minutes)
```bash
# Zip the resized frames
cd frames_resized
zip -r ../frames_resized.zip . -q
cd ..

# Verify zip file
ls -lh frames_resized.zip
# Should be ~50-100 MB
```

---

## 🌐 Vast.ai Setup

### Step 1: Create Account
1. Go to https://vast.ai
2. Sign up / Log in
3. Add payment method
4. Add $5-10 credit (you'll only use $1-2)

### Step 2: Find GPU Instance
1. Click "Search" or "Create"
2. Filter settings:
   - **GPU:** RTX 4090 or RTX 3080
   - **CUDA:** 11.8 or higher
   - **Disk Space:** At least 20 GB
   - **Sort by:** $/hr (cheapest first)
3. Look for:
   - **RTX 4090:** ~$0.40-0.60/hr
   - **RTX 3080:** ~$0.18-0.25/hr

### Step 3: Launch Instance
1. Select "pytorch/pytorch:latest" template (or any PyTorch image)
2. Click "Rent"
3. Wait for instance to start (~1-2 minutes)

### Step 4: Connect via SSH
```bash
# Vast.ai will show you the SSH command, like:
ssh -p 12345 root@ssh.vast.ai -L 8080:localhost:8080

# Or use their web-based SSH terminal (easier)
```

---

## 📤 Upload Files to Vast.ai

### Option A: Using SCP (Recommended)
```bash
# On your local machine
# Replace PORT and HOST with values from vast.ai

# Upload resized frames
scp -P PORT frames_resized.zip root@HOST:~/

# Upload analysis script
scp -P PORT analyze_optimized.py root@HOST:~/

# Upload setup script
scp -P PORT setup_vastai.sh root@HOST:~/
```

### Option B: Using Web Upload
1. In vast.ai instance, click "Files" tab
2. Upload:
   - `frames_resized.zip`
   - `analyze_optimized.py`
   - `setup_vastai.sh`

### Option C: Using wget (if you have a cloud storage)
```bash
# SSH into vast.ai instance
wget https://your-storage.com/frames_resized.zip
wget https://your-storage.com/analyze_optimized.py
```

---

## 🚀 Execute Analysis on Vast.ai

### Step 1: Setup Environment
```bash
# SSH into your vast.ai instance
chmod +x setup_vastai.sh
./setup_vastai.sh
```

### Step 2: Unzip Frames
```bash
unzip frames_resized.zip -d frames_resized
```

### Step 3: Run Analysis
```bash
# Start analysis
python3 analyze_optimized.py

# Or run in background with logs
nohup python3 analyze_optimized.py > analysis.log 2>&1 &

# Monitor progress
tail -f analysis.log
```

### Step 4: Monitor Progress
The script will show:
- Progress bar
- ETA updates every 50 frames
- Current processing rate (frames/second)

**Expected Performance:**
- **RTX 4090:** ~1.5-2 hours (0.5-1.0 frames/sec)
- **RTX 3080:** ~2.5-3 hours (0.3-0.5 frames/sec)

---

## 📥 Download Results

### Method 1: SCP Download
```bash
# On your local machine
scp -P PORT root@HOST:~/analysis_results.csv ./
```

### Method 2: Web Download
1. In vast.ai Files tab
2. Find `analysis_results.csv`
3. Click download

### Method 3: Copy-Paste (Small file)
```bash
# SSH into vast.ai
cat analysis_results.csv

# Copy the output and paste locally
```

---

## 🛑 Stop Instance (IMPORTANT!)

**Don't forget to stop your instance when done!**

1. Go to vast.ai dashboard
2. Find your instance
3. Click "Destroy" or "Stop"
4. Verify it's no longer running

---

## 🏁 Local: Generate Report

```bash
# Back on your local machine
python3 generate_dashboard.py

# View the report
cat DIRECTORS_REPORT.md
```

---

## 💡 Tips & Troubleshooting

### Tip 1: Use Screen/Tmux
```bash
# On vast.ai, use screen to keep session alive
screen -S analysis
python3 analyze_optimized.py
# Press Ctrl+A then D to detach
# Reconnect later with: screen -r analysis
```

### Tip 2: Resume on Failure
The script supports auto-resume. If it crashes:
```bash
# Just run again - it will skip already processed frames
python3 analyze_optimized.py
```

### Tip 3: Test First
```bash
# Test with small sample before full run
# Edit analyze_optimized.py and add [:10] to image_files
# Process just 10 frames to verify everything works
```

### Troubleshooting: CUDA Out of Memory
```bash
# If you get CUDA OOM errors, the GPU is too small
# Either:
# 1. Use a larger GPU (more VRAM)
# 2. Resize images smaller: python3 resize_frames.py 384
```

### Troubleshooting: Slow Upload
```bash
# If frames_resized.zip is too large:
# 1. Resize to 384x384 instead: python3 resize_frames.py 384
# 2. Use JPEG quality 85: edit resize_frames.py line with quality=85
```

---

## 📊 Cost Tracking

| Phase | Time | GPU | Cost |
|-------|------|-----|------|
| Setup | 10 min | RTX 4090 | $0.10 |
| Analysis | 1.5 hrs | RTX 4090 | $0.90 |
| **Total** | **~2 hrs** | **RTX 4090** | **~$1.00** |

---

## ✅ Checklist

**Before Launching:**
- [ ] Resized frames locally (512x512)
- [ ] Created frames_resized.zip
- [ ] Have analyze_optimized.py ready
- [ ] Have setup_vastai.sh ready

**On Vast.ai:**
- [ ] Instance launched
- [ ] Files uploaded
- [ ] Setup script run
- [ ] Frames unzipped
- [ ] Analysis running
- [ ] Progress monitored

**After Completion:**
- [ ] Downloaded analysis_results.csv
- [ ] Generated DIRECTORS_REPORT.md
- [ ] **STOPPED vast.ai instance**

---

Ready to start? Let me know when you want to begin the local prep!
