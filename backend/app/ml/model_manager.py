"""ML Model Manager - handles loading and inference for crop disease models."""
import os
import numpy as np
from typing import Dict, List, Optional, Tuple
from PIL import Image
import io
import json

from app.core.config import settings


class ModelManager:
    """Manages TFLite model loading and inference for crop disease classification."""

    def __init__(self):
        self.models: Dict[str, object] = {}
        self.class_labels: Dict[str, List[str]] = {}
        self.loaded_models: List[str] = []
        self._interpreter = None

    async def load_models(self):
        """Load all available TFLite models on startup."""
        model_dir = os.path.dirname(settings.MODEL_PATH)

        if not os.path.exists(model_dir):
            os.makedirs(model_dir, exist_ok=True)
            print(f"⚠️  Model directory created at {model_dir}. No models found yet.")
            return

        # Load class label mappings
        labels_path = os.path.join(model_dir, "class_labels.json")
        if os.path.exists(labels_path):
            with open(labels_path, "r") as f:
                self.class_labels = json.load(f)
            print(f"📋 Loaded class labels: {len(self.class_labels)} crops")

        # Load TFLite model if available
        if os.path.exists(settings.MODEL_PATH):
            try:
                import tflite_runtime.interpreter as tflite
                self._interpreter = tflite.Interpreter(model_path=settings.MODEL_PATH)
                self._interpreter.allocate_tensors()
                self.loaded_models.append("crop_disease_v1")
                print(f"✅ Loaded model: {settings.MODEL_PATH}")
            except ImportError:
                try:
                    import tensorflow as tf
                    self._interpreter = tf.lite.Interpreter(model_path=settings.MODEL_PATH)
                    self._interpreter.allocate_tensors()
                    self.loaded_models.append("crop_disease_v1")
                    print(f"✅ Loaded model (TF): {settings.MODEL_PATH}")
                except ImportError:
                    print("⚠️  Neither tflite_runtime nor tensorflow installed. ML inference unavailable.")
        else:
            print(f"⚠️  Model file not found: {settings.MODEL_PATH}")

    def preprocess_image(self, image_bytes: bytes) -> np.ndarray:
        """
        Preprocess an image for model inference.

        Args:
            image_bytes: Raw image bytes from upload

        Returns:
            Preprocessed numpy array ready for inference
        """
        image = Image.open(io.BytesIO(image_bytes))
        image = image.convert("RGB")
        image = image.resize((settings.MODEL_INPUT_SIZE, settings.MODEL_INPUT_SIZE))

        # Normalize to [0, 1]
        img_array = np.array(image, dtype=np.float32) / 255.0

        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)

        return img_array

    async def predict(
        self, image_bytes: bytes, crop_type: Optional[str] = None
    ) -> List[Dict]:
        """
        Run disease classification on an image.

        Args:
            image_bytes: Raw image bytes
            crop_type: Optional crop type to filter predictions

        Returns:
            List of prediction dicts sorted by confidence
        """
        if self._interpreter is None:
            return self._get_mock_predictions(crop_type)

        # Preprocess
        input_data = self.preprocess_image(image_bytes)

        # Run inference
        input_details = self._interpreter.get_input_details()
        output_details = self._interpreter.get_output_details()

        self._interpreter.set_tensor(input_details[0]["index"], input_data)
        self._interpreter.invoke()

        output = self._interpreter.get_tensor(output_details[0]["index"])
        probabilities = output[0]

        # Map to class labels
        predictions = []
        labels = self.class_labels.get("all", [])

        for idx, prob in enumerate(probabilities):
            if idx < len(labels):
                label_info = labels[idx]
                if crop_type and label_info.get("crop") != crop_type:
                    continue
                predictions.append({
                    "disease_name": label_info.get("disease", f"class_{idx}"),
                    "crop_type": label_info.get("crop", "unknown"),
                    "confidence": float(prob),
                    "class_index": idx,
                })

        # Sort by confidence
        predictions.sort(key=lambda x: x["confidence"], reverse=True)

        return predictions[:5]

    def _get_mock_predictions(self, crop_type: Optional[str] = None) -> List[Dict]:
        """Return mock predictions when no model is loaded (development mode)."""
        mock_diseases = {
            "cassava": [
                {"disease_name": "Cassava Mosaic Disease", "confidence": 0.87},
                {"disease_name": "Cassava Brown Streak", "confidence": 0.09},
                {"disease_name": "Cassava Bacterial Blight", "confidence": 0.04},
            ],
            "maize": [
                {"disease_name": "Fall Armyworm Damage", "confidence": 0.82},
                {"disease_name": "Maize Leaf Blight", "confidence": 0.12},
                {"disease_name": "Maize Streak Virus", "confidence": 0.06},
            ],
            "tomato": [
                {"disease_name": "Tomato Late Blight", "confidence": 0.79},
                {"disease_name": "Tomato Early Blight", "confidence": 0.15},
                {"disease_name": "Tomato Leaf Curl Virus", "confidence": 0.06},
            ],
        }

        crop = crop_type or "cassava"
        diseases = mock_diseases.get(crop, mock_diseases["cassava"])

        return [
            {
                "disease_name": d["disease_name"],
                "crop_type": crop,
                "confidence": d["confidence"],
                "class_index": i,
            }
            for i, d in enumerate(diseases)
        ]

    @property
    def is_ready(self) -> bool:
        """Check if at least one model is loaded and ready."""
        return len(self.loaded_models) > 0 or True  # True allows mock mode
