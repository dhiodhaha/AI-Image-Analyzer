#!/usr/bin/env python3
"""Desktop Image Analyzer - PyQt6 Version with Polished UI."""

import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QLineEdit, QTextEdit, QFileDialog,
    QMessageBox, QProgressBar, QGroupBox, QSplitter, QStatusBar
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QSize
from PyQt6.QtGui import QPixmap, QFont, QIcon
from PIL import Image
import threading
from analyzer_engine import ImageAnalyzer


class ModelLoadThread(QThread):
    """Thread for loading the AI model."""
    progress = pyqtSignal(str)
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)

    def __init__(self, analyzer):
        super().__init__()
        self.analyzer = analyzer

    def run(self):
        try:
            self.progress.emit("Loading AI model...")
            device_info = self.analyzer.load_model(
                progress_callback=lambda msg: self.progress.emit(msg)
            )
            self.finished.emit(device_info)
        except Exception as e:
            self.error.emit(str(e))


class AnalysisThread(QThread):
    """Thread for analyzing images."""
    progress = pyqtSignal(str)
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)

    def __init__(self, analyzer, image_path):
        super().__init__()
        self.analyzer = analyzer
        self.image_path = image_path

    def run(self):
        try:
            results = self.analyzer.analyze_image(
                self.image_path,
                progress_callback=lambda msg: self.progress.emit(msg)
            )
            self.finished.emit(results)
        except Exception as e:
            self.error.emit(str(e))


class ImageAnalyzerWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.analyzer = ImageAnalyzer()
        self.current_image_path = None
        self.model_loaded = False
        self.current_results = None

        self.init_ui()
        self.start_model_loading()

    def init_ui(self):
        """Initialize the user interface."""
        self.setWindowTitle("AI Image Analyzer - Moondream2")
        self.setMinimumSize(1000, 700)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(10, 10, 10, 10)

        # Create splitter for resizable panels
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel - Image preview
        left_panel = self.create_left_panel()
        splitter.addWidget(left_panel)

        # Right panel - Results
        right_panel = self.create_right_panel()
        splitter.addWidget(right_panel)

        # Set initial sizes (40% left, 60% right)
        splitter.setSizes([400, 600])

        main_layout.addWidget(splitter)

        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Initializing...")

        # Progress bar in status bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumWidth(200)
        self.progress_bar.setVisible(False)
        self.status_bar.addPermanentWidget(self.progress_bar)

    def create_left_panel(self):
        """Create the left panel with image preview."""
        panel = QGroupBox("Image Preview")
        layout = QVBoxLayout()

        # Image label
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setMinimumSize(400, 400)
        self.image_label.setStyleSheet("""
            QLabel {
                background-color: #2b2b2b;
                border: 2px dashed #555;
                border-radius: 8px;
                color: #888;
                font-size: 14px;
            }
        """)
        self.image_label.setText("No image loaded\n\nClick 'Select Image' to begin")
        layout.addWidget(self.image_label, 1)

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        self.select_btn = QPushButton("📁 Select Image")
        self.select_btn.setMinimumHeight(40)
        self.select_btn.setStyleSheet("""
            QPushButton {
                background-color: #0d6efd;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #0b5ed7;
            }
            QPushButton:pressed {
                background-color: #0a58ca;
            }
        """)
        self.select_btn.clicked.connect(self.select_image)
        button_layout.addWidget(self.select_btn)

        self.analyze_btn = QPushButton("🔍 Analyze")
        self.analyze_btn.setMinimumHeight(40)
        self.analyze_btn.setEnabled(False)
        self.analyze_btn.setStyleSheet("""
            QPushButton {
                background-color: #198754;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #157347;
            }
            QPushButton:pressed {
                background-color: #146c43;
            }
            QPushButton:disabled {
                background-color: #6c757d;
            }
        """)
        self.analyze_btn.clicked.connect(self.analyze_image)
        button_layout.addWidget(self.analyze_btn)

        layout.addLayout(button_layout)

        panel.setLayout(layout)
        return panel

    def create_right_panel(self):
        """Create the right panel with results."""
        panel = QGroupBox("Analysis Results")
        layout = QVBoxLayout()
        layout.setSpacing(10)

        # Device info
        self.device_label = QLabel("Device: Loading model...")
        self.device_label.setStyleSheet("color: #0d6efd; font-weight: bold;")
        layout.addWidget(self.device_label)

        # Results fields
        fields = [
            ("Camera Angle", "angle"),
            ("Shot Size", "shot_size"),
            ("Lighting", "lighting"),
            ("Mood", "mood"),
        ]

        self.result_fields = {}
        for label_text, key in fields:
            field_layout = QVBoxLayout()
            field_layout.setSpacing(5)

            label = QLabel(label_text + ":")
            label.setStyleSheet("font-weight: bold; color: #333;")
            field_layout.addWidget(label)

            line_edit = QLineEdit()
            line_edit.setReadOnly(True)
            line_edit.setPlaceholderText("—")
            line_edit.setStyleSheet("""
                QLineEdit {
                    background-color: #f8f9fa;
                    border: 1px solid #dee2e6;
                    border-radius: 4px;
                    padding: 8px;
                    font-size: 13px;
                }
            """)
            field_layout.addWidget(line_edit)

            self.result_fields[key] = line_edit
            layout.addLayout(field_layout)

        # Generated Prompt
        prompt_label = QLabel("Generated Prompt:")
        prompt_label.setStyleSheet("font-weight: bold; color: #333; margin-top: 10px;")
        layout.addWidget(prompt_label)

        self.prompt_text = QTextEdit()
        self.prompt_text.setReadOnly(True)
        self.prompt_text.setPlaceholderText("Analysis results will appear here...")
        self.prompt_text.setStyleSheet("""
            QTextEdit {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 4px;
                padding: 8px;
                font-size: 13px;
            }
        """)
        self.prompt_text.setMaximumHeight(100)
        layout.addWidget(self.prompt_text)

        # Transformation Prompt
        transform_label = QLabel("Transformation Prompt:")
        transform_label.setStyleSheet("font-weight: bold; color: #333;")
        layout.addWidget(transform_label)

        self.transform_text = QTextEdit()
        self.transform_text.setReadOnly(True)
        self.transform_text.setPlaceholderText("Transformation instructions will appear here...")
        self.transform_text.setStyleSheet("""
            QTextEdit {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 4px;
                padding: 8px;
                font-size: 13px;
            }
        """)
        self.transform_text.setMaximumHeight(80)
        layout.addWidget(self.transform_text)

        # Action buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        button_layout.addStretch()

        self.copy_btn = QPushButton("📋 Copy All")
        self.copy_btn.setEnabled(False)
        self.copy_btn.setMinimumHeight(35)
        self.copy_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 6px 12px;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #5c636a;
            }
            QPushButton:disabled {
                background-color: #adb5bd;
            }
        """)
        self.copy_btn.clicked.connect(self.copy_results)
        button_layout.addWidget(self.copy_btn)

        self.export_btn = QPushButton("💾 Export CSV")
        self.export_btn.setEnabled(False)
        self.export_btn.setMinimumHeight(35)
        self.export_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 6px 12px;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #5c636a;
            }
            QPushButton:disabled {
                background-color: #adb5bd;
            }
        """)
        self.export_btn.clicked.connect(self.export_results)
        button_layout.addWidget(self.export_btn)

        layout.addLayout(button_layout)
        layout.addStretch()

        panel.setLayout(layout)
        return panel

    def start_model_loading(self):
        """Start loading the AI model in background."""
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate

        self.load_thread = ModelLoadThread(self.analyzer)
        self.load_thread.progress.connect(self.update_status)
        self.load_thread.finished.connect(self.model_loaded_success)
        self.load_thread.error.connect(self.model_load_error)
        self.load_thread.start()

    def model_loaded_success(self, device_info):
        """Handle successful model loading."""
        self.model_loaded = True
        self.progress_bar.setVisible(False)

        device_text = f"Device: {device_info['device'].upper()} - {device_info['gpu_name']}"
        self.device_label.setText(device_text)
        self.device_label.setStyleSheet("color: #198754; font-weight: bold;")

        self.status_bar.showMessage("Ready! Select an image to analyze.", 5000)

    def model_load_error(self, error_msg):
        """Handle model loading error."""
        self.progress_bar.setVisible(False)
        self.device_label.setText(f"Error: {error_msg}")
        self.device_label.setStyleSheet("color: #dc3545; font-weight: bold;")

        QMessageBox.critical(self, "Model Load Error",
                           f"Failed to load AI model:\n\n{error_msg}")

    def select_image(self):
        """Open file dialog to select image."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Image",
            "",
            "Image Files (*.jpg *.jpeg *.png *.bmp);;All Files (*.*)"
        )

        if file_path:
            self.current_image_path = file_path
            self.display_image(file_path)
            self.analyze_btn.setEnabled(self.model_loaded)
            self.status_bar.showMessage(f"Loaded: {os.path.basename(file_path)}", 3000)

    def display_image(self, image_path):
        """Display the selected image."""
        try:
            # Load and resize image
            img = Image.open(image_path)
            img.thumbnail((500, 500), Image.Resampling.LANCZOS)

            # Save to temp and load with QPixmap
            temp_path = "/tmp/temp_preview.png"
            img.save(temp_path)
            pixmap = QPixmap(temp_path)

            self.image_label.setPixmap(pixmap)
            self.image_label.setStyleSheet("""
                QLabel {
                    background-color: #2b2b2b;
                    border: 2px solid #0d6efd;
                    border-radius: 8px;
                }
            """)

        except Exception as e:
            QMessageBox.critical(self, "Image Error",
                               f"Failed to load image:\n\n{str(e)}")

    def analyze_image(self):
        """Analyze the current image."""
        if not self.current_image_path:
            QMessageBox.warning(self, "No Image", "Please select an image first.")
            return

        if not self.model_loaded:
            QMessageBox.warning(self, "Model Not Ready",
                              "AI model is still loading. Please wait.")
            return

        # Disable buttons
        self.analyze_btn.setEnabled(False)
        self.select_btn.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)

        # Start analysis thread
        self.analysis_thread = AnalysisThread(self.analyzer, self.current_image_path)
        self.analysis_thread.progress.connect(self.update_status)
        self.analysis_thread.finished.connect(self.analysis_finished)
        self.analysis_thread.error.connect(self.analysis_error)
        self.analysis_thread.start()

    def analysis_finished(self, results):
        """Handle analysis completion."""
        self.current_results = results

        # Update UI fields
        self.result_fields['angle'].setText(results.get('angle', '—'))
        self.result_fields['shot_size'].setText(results.get('shot_size', '—'))
        self.result_fields['lighting'].setText(results.get('lighting', '—'))
        self.result_fields['mood'].setText(results.get('mood', '—'))

        self.prompt_text.setPlainText(results.get('generated_prompt', ''))
        self.transform_text.setPlainText(results.get('transformation_prompt', ''))

        # Enable buttons
        self.analyze_btn.setEnabled(True)
        self.select_btn.setEnabled(True)
        self.copy_btn.setEnabled(True)
        self.export_btn.setEnabled(True)
        self.progress_bar.setVisible(False)

        self.status_bar.showMessage("Analysis complete!", 5000)

    def analysis_error(self, error_msg):
        """Handle analysis error."""
        self.analyze_btn.setEnabled(True)
        self.select_btn.setEnabled(True)
        self.progress_bar.setVisible(False)

        QMessageBox.critical(self, "Analysis Error",
                           f"Failed to analyze image:\n\n{error_msg}")

    def update_status(self, message):
        """Update status bar message."""
        self.status_bar.showMessage(message)

    def copy_results(self):
        """Copy all results to clipboard."""
        if not self.current_results:
            return

        results_text = f"""Camera Angle: {self.current_results.get('angle', '')}
Shot Size: {self.current_results.get('shot_size', '')}
Lighting: {self.current_results.get('lighting', '')}
Mood: {self.current_results.get('mood', '')}

Generated Prompt:
{self.current_results.get('generated_prompt', '')}

Transformation Prompt:
{self.current_results.get('transformation_prompt', '')}
"""

        clipboard = QApplication.clipboard()
        clipboard.setText(results_text)

        QMessageBox.information(self, "Copied", "Results copied to clipboard!")

    def export_results(self):
        """Export results to CSV."""
        if not self.current_results or not self.current_image_path:
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export Results",
            "analysis_result.csv",
            "CSV Files (*.csv);;All Files (*.*)"
        )

        if file_path:
            try:
                import csv
                with open(file_path, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(['Field', 'Value'])
                    writer.writerow(['Filename', os.path.basename(self.current_image_path)])
                    writer.writerow(['Camera Angle', self.current_results.get('angle', '')])
                    writer.writerow(['Shot Size', self.current_results.get('shot_size', '')])
                    writer.writerow(['Lighting', self.current_results.get('lighting', '')])
                    writer.writerow(['Mood', self.current_results.get('mood', '')])
                    writer.writerow(['Generated Prompt', self.current_results.get('generated_prompt', '')])
                    writer.writerow(['Transformation Prompt', self.current_results.get('transformation_prompt', '')])

                QMessageBox.information(self, "Exported",
                                      f"Results saved to:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Export Error",
                                   f"Failed to export:\n\n{str(e)}")


def main():
    app = QApplication(sys.argv)

    # Set application style
    app.setStyle('Fusion')

    # Set global font
    font = QFont("Segoe UI", 10)
    app.setFont(font)

    window = ImageAnalyzerWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
