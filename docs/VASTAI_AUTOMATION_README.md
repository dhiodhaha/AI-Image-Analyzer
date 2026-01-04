# Vast.ai Automation Scripts - Quick Guide

## 🚀 Super Simple 3-Step Process

### Step 1: Deploy Everything Automatically
```bash
cd /home/dhio/activeproject/scrapGoogleDriveVideo
./vastai_auto_deploy.sh
```

**What it does:**
- ✅ Tests connection to vast.ai
- ✅ Uploads frames (34 MB)
- ✅ Uploads analysis script
- ✅ Installs dependencies
- ✅ Extracts frames
- ✅ Starts analysis in background
- ⏱️ Takes ~5 minutes

**Output:**
```
✅ ANALYSIS IS NOW RUNNING ON VAST.AI

📊 Monitor progress:
   ./vastai_monitor.sh

📥 Download results (after ~2 hours):
   ./vastai_download.sh
```

---

### Step 2: Monitor Progress (Optional)
```bash
./vastai_monitor.sh
```

**What it shows:**
- Current progress (e.g., 450/976 frames)
- Cache hit rate
- Recent log output
- Estimated time remaining

**Run this anytime** to check how it's going!

---

### Step 3: Download Results (After ~2 hours)
```bash
./vastai_download.sh
```

**What it does:**
- ✅ Checks if analysis is complete
- ✅ Downloads analysis_results.csv
- ✅ Downloads analysis.log
- ✅ Shows summary statistics
- ✅ Reminds you to stop the instance

---

## 🛑 Step 4: STOP THE INSTANCE!
```bash
./vastai_stop_instance.sh  # Reminder script
```

Then manually stop at: https://vast.ai/console/instances/

---

## 📋 Complete Command Reference

### All-in-One Deployment
```bash
./vastai_auto_deploy.sh    # Start everything automatically
```

### Monitoring
```bash
./vastai_monitor.sh         # Check progress anytime
```

### Download Results
```bash
./vastai_download.sh        # Download when complete
```

### Stop Reminder
```bash
./vastai_stop_instance.sh   # Reminder to stop instance
```

---

## ⏰ Timeline

| Time | Action |
|------|--------|
| **Now** | Run `./vastai_auto_deploy.sh` |
| +5 min | Deployment complete, analysis running |
| +30 min | (Optional) Run `./vastai_monitor.sh` to check |
| +1 hour | (Optional) Run `./vastai_monitor.sh` to check |
| +2 hours | Run `./vastai_download.sh` to get results |
| +2 hours | **STOP INSTANCE** at vast.ai console |

---

## 🎯 Expected Output

### After Deployment:
```
✅ Connection successful!
✅ Files uploaded successfully!
✅ Environment ready!
✅ Frames extracted!
✅ Analysis running in background!

📊 Processing 976 frames with smart caching
⏱️  Estimated time: ~2 hours
💰 Estimated cost: ~$1.00
```

### After Download:
```
✅ Download complete!

📊 ANALYSIS SUMMARY
════════════════════════════════════════════════════════

✅ Frames processed: 976 / 976
📄 Results file: analysis_results.csv
📋 Log file: analysis.log

Cache performance:
   Cache hits: 391 (40.1%)
   Time saved: 130 minutes

Unique angle combinations found:
   - Eye level|Medium shot
   - Low angle|Wide shot
   - High angle|Close-up
   ...
```

---

## 🔧 Troubleshooting

### "Connection refused"
```bash
# Check instance is running at:
https://vast.ai/console/instances/

# Try again:
./vastai_auto_deploy.sh
```

### "Analysis not running"
```bash
# Check logs:
./vastai_monitor.sh

# If failed, reconnect and restart:
ssh -p 38246 root@220.130.209.122
cd /workspace
python3 analyze_optimized_cached.py frames_resized analysis_results.csv
```

### "File not found"
```bash
# Re-upload:
./vastai_auto_deploy.sh
```

---

## 📊 What You Get

**Files downloaded to your project directory:**
- `analysis_results.csv` - All 976 frames analyzed
- `analysis.log` - Complete processing log

**CSV includes:**
- filename, episode, timestamp
- angle, shot_size, lighting, mood
- generated_prompt (full description)
- transformation_prompt (pose instructions)

---

## 💰 Cost Tracking

**Total cost: ~$1.00**
- Deployment: Free (5 minutes)
- Analysis: ~$1.00 (2 hours @ $0.50/hr)
- Download: Free (2 minutes)

**If you forget to stop the instance:**
- Every extra hour = $0.50
- 10 hours = $5.00
- 24 hours = $12.00

**Always stop the instance after downloading!**

---

## ✅ Success Checklist

- [ ] Ran `./vastai_auto_deploy.sh`
- [ ] Saw "Analysis running in background!"
- [ ] (Optional) Checked progress with `./vastai_monitor.sh`
- [ ] Waited ~2 hours
- [ ] Ran `./vastai_download.sh`
- [ ] Got `analysis_results.csv` with 977 lines
- [ ] **STOPPED THE INSTANCE** (CRITICAL!)

---

## 🎉 That's It!

You just need to run **one command** and wait 2 hours!

```bash
./vastai_auto_deploy.sh
```

Then come back later and run:

```bash
./vastai_download.sh
```

**Everything else is automatic!** 🚀

---

## 📞 Quick Help

**Issue:** Something's not working
**Solution:** Run `./vastai_monitor.sh` to see what's happening

**Issue:** Want to see live progress
**Solution:** `ssh -p 38246 root@220.130.209.122 'tail -f /workspace/analysis.log'`

**Issue:** Need to restart analysis
**Solution:** SSH in and run the python command manually

---

**Questions?** All scripts have comments explaining each step!
