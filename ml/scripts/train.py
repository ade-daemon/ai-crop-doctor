"""
AI Crop Doctor - Model Training Pipeline
Trains a MobileNetV2-based crop disease classifier on Nigerian farm imagery.
"""
import argparse
import os
import yaml
import json
from datetime import datetime


def load_config(config_path: str) -> dict:
    """Load training configuration from YAML file."""
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def build_model(num_classes: int, input_size: int = 224):
    """
    Build a MobileNetV2-based classifier optimized for on-device inference.

    Architecture chosen for:
    - Small model size (~14MB before quantization, ~3.5MB after)
    - Fast inference on mid-range Android devices (< 200ms)
    - Strong transfer learning from ImageNet features
    """
    import tensorflow as tf

    base_model = tf.keras.applications.MobileNetV2(
        input_shape=(input_size, input_size, 3),
        include_top=False,
        weights="imagenet",
    )

    # Freeze base model layers initially
    base_model.trainable = False

    model = tf.keras.Sequential([
        base_model,
        tf.keras.layers.GlobalAveragePooling2D(),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(256, activation="relu"),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(num_classes, activation="softmax"),
    ])

    return model, base_model


def create_data_generators(config: dict):
    """
    Create training and validation data generators with augmentation.

    Augmentation strategy designed for field photos:
    - Random rotation (crops photographed at various angles)
    - Random brightness (varying lighting conditions)
    - Random zoom (photos taken at different distances)
    - Horizontal flip (symmetry of leaf patterns)
    """
    import tensorflow as tf

    train_datagen = tf.keras.preprocessing.image.ImageDataGenerator(
        rescale=1.0 / 255,
        rotation_range=30,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.15,
        zoom_range=0.2,
        horizontal_flip=True,
        brightness_range=[0.7, 1.3],
        fill_mode="nearest",
        validation_split=0.2,
    )

    input_size = config.get("input_size", 224)
    batch_size = config.get("batch_size", 32)
    data_dir = config.get("data_dir", "datasets/nigerian_crops")

    train_generator = train_datagen.flow_from_directory(
        data_dir,
        target_size=(input_size, input_size),
        batch_size=batch_size,
        class_mode="categorical",
        subset="training",
        shuffle=True,
    )

    val_generator = train_datagen.flow_from_directory(
        data_dir,
        target_size=(input_size, input_size),
        batch_size=batch_size,
        class_mode="categorical",
        subset="validation",
        shuffle=False,
    )

    return train_generator, val_generator


def train(config: dict):
    """Execute the full training pipeline."""
    import tensorflow as tf

    print("=" * 60)
    print("  AI Crop Doctor - Training Pipeline")
    print("=" * 60)
    print(f"  Config: {json.dumps(config, indent=2)}")
    print("=" * 60)

    # Create data generators
    print("\n📂 Loading dataset...")
    train_gen, val_gen = create_data_generators(config)
    num_classes = train_gen.num_classes
    class_names = list(train_gen.class_indices.keys())
    print(f"  Classes: {num_classes}")
    print(f"  Training samples: {train_gen.samples}")
    print(f"  Validation samples: {val_gen.samples}")

    # Build model
    print("\n🏗️  Building model...")
    model, base_model = build_model(num_classes, config.get("input_size", 224))
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=config.get("learning_rate", 1e-3)),
        loss="categorical_crossentropy",
        metrics=["accuracy", tf.keras.metrics.TopKCategoricalAccuracy(k=3, name="top3_accuracy")],
    )
    model.summary()

    # Callbacks
    output_dir = config.get("output_dir", "outputs")
    os.makedirs(output_dir, exist_ok=True)

    callbacks = [
        tf.keras.callbacks.ModelCheckpoint(
            os.path.join(output_dir, "best_model.h5"),
            monitor="val_accuracy",
            save_best_only=True,
            verbose=1,
        ),
        tf.keras.callbacks.EarlyStopping(
            monitor="val_accuracy",
            patience=config.get("early_stopping_patience", 5),
            restore_best_weights=True,
            verbose=1,
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss",
            factor=0.5,
            patience=3,
            min_lr=1e-7,
            verbose=1,
        ),
        tf.keras.callbacks.CSVLogger(os.path.join(output_dir, "training_log.csv")),
    ]

    # Phase 1: Train top layers only
    print("\n🚀 Phase 1: Training top layers...")
    history_phase1 = model.fit(
        train_gen,
        epochs=config.get("phase1_epochs", 10),
        validation_data=val_gen,
        callbacks=callbacks,
    )

    # Phase 2: Fine-tune deeper layers
    print("\n🔧 Phase 2: Fine-tuning deeper layers...")
    base_model.trainable = True
    # Freeze first 100 layers, fine-tune the rest
    for layer in base_model.layers[:100]:
        layer.trainable = False

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=config.get("fine_tune_lr", 1e-5)),
        loss="categorical_crossentropy",
        metrics=["accuracy", tf.keras.metrics.TopKCategoricalAccuracy(k=3, name="top3_accuracy")],
    )

    history_phase2 = model.fit(
        train_gen,
        epochs=config.get("phase2_epochs", 20),
        validation_data=val_gen,
        callbacks=callbacks,
    )

    # Save class labels mapping
    class_labels = {
        "all": [
            {"crop": name.split("___")[0], "disease": name.split("___")[1] if "___" in name else name}
            for name in class_names
        ],
        "class_to_index": train_gen.class_indices,
        "num_classes": num_classes,
        "model_version": config.get("version", "v0.1.0"),
        "trained_at": datetime.now().isoformat(),
    }

    with open(os.path.join(output_dir, "class_labels.json"), "w") as f:
        json.dump(class_labels, f, indent=2)

    print(f"\n✅ Training complete!")
    print(f"  Best model saved to: {output_dir}/best_model.h5")
    print(f"  Class labels saved to: {output_dir}/class_labels.json")

    return model


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train crop disease classifier")
    parser.add_argument("--config", type=str, default="configs/baseline.yaml", help="Path to config YAML")
    args = parser.parse_args()

    config = load_config(args.config)
    train(config)
