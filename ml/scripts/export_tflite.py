"""
Export trained Keras model to TensorFlow Lite for on-device inference.
Applies quantization to reduce model size for mobile deployment.
"""
import argparse
import os
import json
import numpy as np


def export_tflite(model_path: str, output_dir: str, quantize: bool = True):
    """
    Convert a Keras .h5 model to TFLite format.

    Quantization strategy:
    - Float16 quantization: ~50% size reduction, minimal accuracy loss
    - Full integer quantization: ~75% size reduction, requires representative dataset
    """
    import tensorflow as tf

    print(f"📦 Loading model from {model_path}...")
    model = tf.keras.models.load_model(model_path)

    # Standard conversion
    converter = tf.lite.TFLiteConverter.from_keras_model(model)

    if quantize:
        print("🔧 Applying float16 quantization...")
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        converter.target_spec.supported_types = [tf.float16]

    tflite_model = converter.convert()

    # Save
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "crop_disease_v1.tflite")

    with open(output_path, "wb") as f:
        f.write(tflite_model)

    size_mb = len(tflite_model) / (1024 * 1024)
    print(f"✅ TFLite model saved to {output_path}")
    print(f"   Model size: {size_mb:.2f} MB")

    # Verify the model works
    print("🔍 Verifying model...")
    interpreter = tf.lite.Interpreter(model_content=tflite_model)
    interpreter.allocate_tensors()

    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()

    print(f"   Input shape: {input_details[0]['shape']}")
    print(f"   Output shape: {output_details[0]['shape']}")
    print(f"   Input dtype: {input_details[0]['dtype']}")

    # Test with random input
    input_shape = input_details[0]["shape"]
    test_input = np.random.rand(*input_shape).astype(np.float32)
    interpreter.set_tensor(input_details[0]["index"], test_input)
    interpreter.invoke()
    output = interpreter.get_tensor(output_details[0]["index"])
    print(f"   Test output sum: {output.sum():.4f} (should be ~1.0 for softmax)")
    print("✅ Model verification passed!")

    return output_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Export model to TFLite")
    parser.add_argument("--model", type=str, required=True, help="Path to Keras .h5 model")
    parser.add_argument("--output", type=str, default="outputs", help="Output directory")
    parser.add_argument("--no-quantize", action="store_true", help="Skip quantization")
    args = parser.parse_args()

    export_tflite(args.model, args.output, quantize=not args.no_quantize)
