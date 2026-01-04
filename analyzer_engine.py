#!/usr/bin/env python3
"""Backend analysis engine for single image analysis - Desktop App."""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from PIL import Image


class ImageAnalyzer:
    """Single image analyzer using moondream2 model."""

    def __init__(self, model_id="vikhyatk/moondream2", revision="2024-08-26"):
        self.model_id = model_id
        self.revision = revision
        self.model = None
        self.tokenizer = None
        self.device = None

    def load_model(self, progress_callback=None):
        """Load the AI model. Call this once on startup."""
        if self.model is not None:
            return  # Already loaded

        if progress_callback:
            progress_callback("Detecting GPU...")

        # Setup device
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        device_info = {
            'device': self.device,
            'gpu_name': torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU Only',
            'vram': f"{torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB" if torch.cuda.is_available() else 'N/A'
        }

        if progress_callback:
            progress_callback(f"Loading model on {device_info['device'].upper()}...")

        # Load model
        self.model = AutoModelForCausalLM.from_pretrained(
            self.model_id,
            trust_remote_code=True,
            revision=self.revision
        ).to(self.device)

        self.tokenizer = AutoTokenizer.from_pretrained(
            self.model_id,
            revision=self.revision
        )

        if progress_callback:
            progress_callback("Model loaded successfully!")

        return device_info

    def analyze_image(self, image_path, progress_callback=None):
        """
        Analyze a single image.

        Args:
            image_path: Path to image file
            progress_callback: Optional callback function for progress updates

        Returns:
            Dictionary with analysis results
        """
        if self.model is None:
            raise RuntimeError("Model not loaded. Call load_model() first.")

        if progress_callback:
            progress_callback("Loading image...")

        # Load image
        image = Image.open(image_path)
        enc_image = self.model.encode_image(image)

        results = {}

        # Question 1: Camera angle
        if progress_callback:
            progress_callback("Analyzing camera angle...")

        results['angle'] = self.model.answer_question(
            enc_image,
            "What is the camera angle? Answer with only: eye level, low angle, high angle, or bird's eye view.",
            self.tokenizer
        ).strip()

        # Question 2: Shot size
        if progress_callback:
            progress_callback("Analyzing shot size...")

        results['shot_size'] = self.model.answer_question(
            enc_image,
            "What is the shot size? Answer with only: close-up, medium shot, or wide shot.",
            self.tokenizer
        ).strip()

        # Question 3: Lighting and mood
        if progress_callback:
            progress_callback("Analyzing lighting and mood...")

        lighting_mood = self.model.answer_question(
            enc_image,
            "Describe the lighting and mood in 3-4 words.",
            self.tokenizer
        ).strip()

        # Split lighting/mood
        parts = lighting_mood.split(',') if ',' in lighting_mood else lighting_mood.split()
        results['lighting'] = parts[0].strip() if parts else "Unknown"
        results['mood'] = parts[-1].strip() if len(parts) > 1 else "Unknown"

        # Question 4: Generated prompt
        if progress_callback:
            progress_callback("Generating image description...")

        results['generated_prompt'] = self.model.answer_question(
            enc_image,
            "Describe this image as a detailed prompt for image generation. Include the subject, pose, camera angle, shot type, lighting, and mood. Keep it concise.",
            self.tokenizer
        ).strip()

        # Question 5: Transformation prompt
        if progress_callback:
            progress_callback("Generating transformation prompt...")

        results['transformation_prompt'] = self.model.answer_question(
            enc_image,
            "Describe how to pose a character to match this image. Answer in one short sentence starting with 'Turn character' or 'Position character'. Include: direction facing, camera angle, and shot distance.",
            self.tokenizer
        ).strip()

        if progress_callback:
            progress_callback("Analysis complete!")

        return results

    def is_loaded(self):
        """Check if model is loaded."""
        return self.model is not None
