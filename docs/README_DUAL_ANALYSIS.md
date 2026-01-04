# Video Frame Analysis - Dual Capability System

## Overview

This system analyzes video frames using AI (Moondream2) to extract **two types of information**:

### 1. Structured Attributes
- Camera angle (eye level, low angle, high angle, bird's eye view)
- Shot size (close-up, medium shot, wide shot)
- Lighting type
- Scene mood

### 2. Generated Prompts (NEW!)
- Complete descriptive prompts that could recreate the image
- Suitable for text-to-image generation training
- Detailed scene descriptions including subjects, poses, settings, and atmosphere

---

## Quick Start

### Test Locally (3 samples)
```bash
source venv/bin/activate
python3 test_sample_local.py 3

# Check results
cat local_test_results.csv
ls local_test_samples/
```

### Deploy to Vast.ai
See `DEPLOY_VASTAI_WITH_PROMPTS.md` for complete deployment guide.

---

## Output Example

```csv
filename,episode,timestamp,angle,shot_size,lighting,mood,generated_prompt
Dark_Christmas_EP01.jpg,EP01,00:00:05,Eye level,Medium shot,Dim,Warm,"A woman and a boy stand in a dimly lit room, their faces illuminated by the warm glow of a fireplace. The woman, wearing a black dress, stands to the left of the boy, who is dressed in a dark suit. The fireplace is adorned with a Christmas tree and presents, casting a soft light that illuminates the scene."
```

---

## File Structure

```
scrapGoogleDriveVideo/
│
├── test_sample_local.py          # Test locally with N samples
├── analyze_with_preview.py       # Full analysis with preview images
├── analyze_optimized.py          # Optimized for vast.ai deployment
├── visualize_analysis.py         # Create visualization overlays
│
├── frames_resized/               # Input: Resized video frames (512x512)
├── local_test_samples/           # Output: Local test previews
├── analysis_results.csv          # Output: Main results file
│
├── DEPLOY_VASTAI_WITH_PROMPTS.md # Deployment guide
├── PROMPT_CUSTOMIZATION_GUIDE.md # How to customize prompts
└── README_DUAL_ANALYSIS.md       # This file
```

---

## Scripts Explained

### 1. test_sample_local.py
**Purpose**: Test analysis on a small sample before full deployment

**Usage**:
```bash
python3 test_sample_local.py [NUM_SAMPLES]
python3 test_sample_local.py 5  # Test with 5 frames
```

**Output**:
- `local_test_results.csv` - Analysis results
- `local_test_samples/*.jpg` - Preview images with overlays

**When to use**: Before every vast.ai deployment to verify quality

---

### 2. analyze_optimized.py
**Purpose**: Fast GPU-optimized analysis for vast.ai

**Usage**:
```bash
python3 analyze_optimized.py [INPUT_DIR] [OUTPUT_CSV]
python3 analyze_optimized.py frames_resized analysis_results.csv
```

**Features**:
- 4 questions per frame (angle, shot, lighting+mood, prompt)
- Auto-resume if interrupted
- Progress tracking every 50 frames
- Optimized for cloud GPU

**Performance**: ~2-3 hours for 976 frames on RTX 4090

---

### 3. analyze_with_preview.py
**Purpose**: Same as optimized but generates preview images

**Usage**:
```bash
python3 analyze_with_preview.py [INPUT_DIR] [OUTPUT_CSV]
```

**Features**:
- Everything from analyze_optimized.py
- PLUS: Generates 2 preview images at 25% and 50% progress
- Preview images saved to `preview_samples/`

**Use case**: When you want quality verification during long runs

---

### 4. visualize_analysis.py
**Purpose**: Create visualizations from completed analysis

**Usage**:
```bash
python3 visualize_analysis.py [CSV_FILE]
python3 visualize_analysis.py analysis_results.csv
```

**Output**:
- `visualization_samples/` - 20 sample images with overlays
- `angle_comparison.jpg` - Grid showing examples of each angle type

**Use case**: After analysis to verify quality and showcase results

---

## Customization

### Change Prompt Generation Style

Edit the prompt in `analyze_frame_quick()` function:

**Current (balanced):**
```python
"Describe this image as a detailed prompt for image generation. Include the subject, pose, camera angle, shot type, lighting, and mood. Keep it concise."
```

**Cinematic style:**
```python
"Describe this as a cinematic scene with camera movement, depth of field, color grading, and emotional tone."
```

**Short style:**
```python
"Describe this image in one sentence for image generation."
```

See `PROMPT_CUSTOMIZATION_GUIDE.md` for more examples.

---

## Analysis Workflow

### Recommended Workflow:

1. **Prepare frames** (already done)
   ```bash
   ls frames_resized/  # 976 frames, 512x512
   ```

2. **Test locally**
   ```bash
   python3 test_sample_local.py 5
   ```

3. **Review test results**
   ```bash
   cat local_test_results.csv
   # Check: Are angles correct? Are prompts good?
   ```

4. **Deploy to vast.ai**
   ```bash
   # Follow DEPLOY_VASTAI_WITH_PROMPTS.md
   ```

5. **Download results**
   ```bash
   scp -P [PORT] root@[IP]:/workspace/analysis_results.csv ./
   ```

6. **Create visualizations**
   ```bash
   python3 visualize_analysis.py analysis_results.csv
   ```

7. **Use the data**
   - Train text-to-image models
   - Create searchable scene database
   - Analyze cinematography patterns
   - Generate datasets

---

## Performance & Costs

### Local Testing (RTX 4060 Ti)
- **Speed**: ~60 seconds per frame
- **976 frames**: ~16 hours
- **Cost**: Free (electricity only)
- **Use case**: Small samples (3-10 frames)

### Vast.ai (RTX 4090)
- **Speed**: ~10 seconds per frame
- **976 frames**: ~2.5 hours
- **Cost**: ~$1.20 total
- **Use case**: Full production runs

---

## CSV Output Format

| Column | Type | Example |
|--------|------|---------|
| filename | string | `Dark_Christmas_EP01_scene-001_00-00-05.000.jpg` |
| episode | string | `EP01` |
| timestamp | string | `00:00:05.000` |
| angle | enum | `Eye level`, `Low angle`, `High angle`, `Bird's eye view` |
| shot_size | enum | `Close-up`, `Medium shot`, `Wide shot` |
| lighting | string | `Dim`, `Bright`, `Natural`, `Dark`, etc. |
| mood | string | `Warm`, `Tense`, `Calm`, `Mysterious`, etc. |
| **generated_prompt** | **string** | **Full descriptive prompt (1-3 sentences)** |

---

## Use Cases

### 1. Text-to-Image Training Data
```python
import pandas as pd
df = pd.read_csv('analysis_results.csv')

# Create caption pairs
for idx, row in df.iterrows():
    image_file = row['filename']
    caption = row['generated_prompt']
    # Use for training Stable Diffusion, etc.
```

### 2. Scene Search
```python
# Find specific scenes
outdoor = df[df['generated_prompt'].str.contains('outdoor|forest', case=False)]
characters = df[df['generated_prompt'].str.contains('woman|man', case=False)]
```

### 3. Cinematography Analysis
```python
# Analyze angle distribution
angle_dist = df['angle'].value_counts()
print(angle_dist)

# Find low-angle action scenes
low_angle = df[df['angle'] == 'Low angle']
```

### 4. Dataset Creation
```python
# Export for image generation training
df[['filename', 'generated_prompt']].to_json('training_data.json', orient='records')
```

---

## Troubleshooting

### Generated prompts are too short
Modify the prompt to ask for more detail:
```python
"Write a detailed, comprehensive prompt describing every element in this image..."
```

### Analysis is too slow locally
Use vast.ai - it's 6x faster and costs ~$1.20 total

### Missing 'generated_prompt' column
Re-run analysis with updated scripts:
```bash
rm analysis_results.csv
python3 analyze_optimized.py
```

### Out of memory on GPU
Your frames are already resized to 512x512, should be fine.
If issues persist, use a larger GPU on vast.ai.

---

## Documentation

- **DEPLOY_VASTAI_WITH_PROMPTS.md** - Complete deployment guide
- **PROMPT_CUSTOMIZATION_GUIDE.md** - Customize AI prompts
- **VISUALIZATION_GUIDE.md** - Create visualizations
- **README_DUAL_ANALYSIS.md** - This file

---

## What's Next?

1. ✅ Scripts updated with prompt generation
2. ✅ Tested locally (see `local_test_results.csv`)
3. ⏭️ Deploy to vast.ai for full analysis
4. ⏭️ Download and use the generated prompts

**Ready to deploy?** See `DEPLOY_VASTAI_WITH_PROMPTS.md`

---

## Summary

This system now gives you **BOTH**:
- ✅ Structured cinematography data (angles, shots, lighting, mood)
- ✅ Natural language prompts for each frame

Use it for:
- 🎨 Training text-to-image models
- 🔍 Searchable scene databases
- 📊 Cinematography analysis
- 🎬 Content understanding
- 🤖 AI/ML datasets

**Cost**: ~$1.20 for 976 frames on vast.ai
**Time**: ~2.5 hours on RTX 4090

Good luck! 🚀
