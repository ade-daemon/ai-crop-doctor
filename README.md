# 🌿 AI Crop Doctor

**Offline-capable, multilingual AI crop disease diagnosis and advisory for Nigerian smallholder farmers.**

AI Crop Doctor uses on-device machine learning to diagnose crop diseases and pest infestations from smartphone photos, then provides treatment recommendations tailored to locally available inputs. Built on a disease image dataset collected from Nigerian farms.

![Status](https://img.shields.io/badge/status-work%20in%20progress-yellow)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.10+-blue)
![React Native](https://img.shields.io/badge/react%20native-0.73+-purple)

---

## 🎯 Problem

- Nigerian smallholder farmers lose **40-50% of crop yields** annually to pests and diseases
- Fewer than **5,000 extension agents** serve over **70 million farming households**
- Existing AI crop tools (Plantix, etc.) are trained on non-African datasets with limited accuracy on Nigerian crop varieties
- Most rural areas have **intermittent or no internet connectivity**

## 💡 Solution

A mobile app that:
- **Diagnoses crop diseases** from phone camera photos using on-device ML (works offline)
- Covers **15 Nigerian staple and cash crops** (cassava, maize, rice, yam, cowpea, tomato, pepper, plantain, cocoa, soybean, sorghum, millet, groundnut, melon, okra)
- Provides **treatment recommendations** using locally available inputs
- Supports **voice interaction in Yoruba, Hausa, Igbo, and Pidgin English**
- Creates **geo-tagged outbreak maps** for agricultural authorities

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                  Mobile App                      │
│           (React Native + TFLite)                │
│                                                  │
│  ┌──────────┐  ┌──────────┐  ┌───────────────┐  │
│  │  Camera   │  │ Offline  │  │   Voice AI    │  │
│  │ Diagnosis │  │   ML     │  │ (Yoruba/Hausa │  │
│  │           │  │ Inference│  │  Igbo/Pidgin) │  │
│  └──────────┘  └──────────┘  └───────────────┘  │
│                      │                           │
│              ┌───────┴────────┐                  │
│              │  Local Storage │                  │
│              │  (SQLite/MMKV) │                  │
│              └───────┬────────┘                  │
└──────────────────────┼───────────────────────────┘
                       │ (when online)
                       ▼
┌─────────────────────────────────────────────────┐
│                Backend API                       │
│              (FastAPI + Python)                   │
│                                                  │
│  ┌──────────┐  ┌──────────┐  ┌───────────────┐  │
│  │ Diagnosis │  │ Outbreak │  │   Treatment   │  │
│  │   Sync    │  │ Mapping  │  │  Recommender  │  │
│  └──────────┘  └──────────┘  └───────────────┘  │
│                                                  │
│  ┌──────────────────────────────────────────┐    │
│  │         ML Pipeline (TensorFlow)         │    │
│  │    Training → Optimization → TFLite      │    │
│  └──────────────────────────────────────────┘    │
└─────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
ai-crop-doctor/
├── backend/                    # Python FastAPI backend
│   ├── app/
│   │   ├── api/                # API route handlers
│   │   ├── core/               # Config, security, database
│   │   ├── ml/                 # ML inference engine
│   │   ├── models/             # Database models (SQLAlchemy)
│   │   ├── schemas/            # Pydantic request/response schemas
│   │   ├── services/           # Business logic layer
│   │   └── utils/              # Helper utilities
│   ├── tests/                  # Backend test suite
│   ├── scripts/                # Data processing & admin scripts
│   └── data/                   # Local data storage
│       ├── raw/                # Raw uploaded images
│       ├── processed/          # Preprocessed training data
│       └── models/             # Trained model artifacts
├── mobile/                     # React Native mobile app
│   ├── src/
│   │   ├── screens/            # App screens
│   │   ├── components/         # Reusable UI components
│   │   ├── services/           # API, ML inference, storage
│   │   ├── utils/              # Helpers and formatters
│   │   ├── navigation/         # React Navigation config
│   │   ├── hooks/              # Custom React hooks
│   │   ├── constants/          # App-wide constants
│   │   └── assets/             # Images, fonts, model files
│   └── __tests__/              # Mobile test suite
├── ml/                         # ML training pipeline
│   ├── notebooks/              # Jupyter notebooks for EDA
│   ├── datasets/               # Dataset configs and splits
│   ├── models/                 # Model architecture definitions
│   ├── scripts/                # Training, evaluation, export
│   └── configs/                # Hyperparameter configs
├── docs/                       # Documentation
│   ├── api/                    # API documentation
│   ├── architecture/           # System design docs
│   └── guides/                 # Setup and usage guides
├── infrastructure/             # Deployment configs
│   ├── docker/                 # Dockerfiles
│   ├── nginx/                  # Reverse proxy config
│   └── scripts/                # Deployment scripts
└── .github/
    └── workflows/              # CI/CD pipelines
```

## 🚀 Quick Start

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

### Mobile

```bash
cd mobile
npm install
npx react-native start
# In a new terminal:
npx react-native run-android
```

### ML Pipeline

```bash
cd ml
pip install -r requirements.txt
python scripts/train.py --config configs/baseline.yaml
python scripts/export_tflite.py --model outputs/best_model.h5
```

## 🌾 Supported Crops (v1)

| Crop | Diseases Covered | Status |
|------|-----------------|--------|
| Cassava | Mosaic, Brown Streak, Bacterial Blight, Green Mite | 🔄 In Progress |
| Maize | Fall Armyworm, Leaf Blight, Streak Virus, Rust | 🔄 In Progress |
| Rice | Blast, Brown Spot, Leaf Scald, Bacterial Blight | 📋 Planned |
| Tomato | Early Blight, Late Blight, Leaf Curl, Bacterial Wilt | 📋 Planned |
| Yam | Anthracnose, Leaf Spot, Mosaic Virus | 📋 Planned |
| Cowpea | Aphid damage, Mosaic, Cercospora Leaf Spot | 📋 Planned |
| Pepper | Bacterial Spot, Anthracnose, Phytophthora | 📋 Planned |
| Plantain | Black Sigatoka, Bunchy Top, Panama Disease | 📋 Planned |
| Cocoa | Black Pod, Swollen Shoot, Capsid damage | 📋 Planned |
| Soybean | Rust, Frogeye Leaf Spot, Bacterial Pustule | 📋 Planned |
| Sorghum | Anthracnose, Grain Mold, Striga | 📋 Planned |
| Millet | Downy Mildew, Ergot, Smut | 📋 Planned |
| Groundnut | Early Leaf Spot, Late Leaf Spot, Rosette | 📋 Planned |
| Melon | Downy Mildew, Powdery Mildew, Anthracnose | 📋 Planned |
| Okra | Yellow Vein Mosaic, Leaf Curl, Flea Beetle | 📋 Planned |

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Priority areas:
- **Dataset collection**: Photographing diseased crops on Nigerian farms
- **Model improvement**: Training and fine-tuning disease classifiers
- **Localization**: Translating treatment guides into Nigerian languages
- **Testing**: Field testing with farming communities

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## 👤 Author

**Adedamola Fasakin**
- Chemical Engineer (Obafemi Awolowo University)
- M.Sc. Computer Science (in progress)
- AYuTe Africa Challenge Nigeria 2026 Participant

---

*Built with ❤️ for Nigerian smallholder farmers*
