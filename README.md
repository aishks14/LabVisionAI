# 🧠 LabVisionAI

> AI-powered Laboratory Report OCR platform — **YOLOv8 detection · PaddleOCR recognition · Streamlit application**

LabVisionAI converts scanned laboratory reports (PDF or image) into clean, structured, editable data. A custom-trained YOLO model locates the report fields, PaddleOCR reads each detected region, and a post-processing chain normalizes the text, maps it to canonical fields, and assembles a validated results table ready for CSV, Excel, or JSON export.

The platform covers the **entire ML lifecycle in one application**: annotate → build datasets → train → validate → register → deploy → run inference — backed by a layered service/repository architecture, role-based authentication, and a full audit trail.

---

## ✨ Feature Highlights

| Area | Capabilities |
|---|---|
| **Document ingestion** | PDF (PyMuPDF) and image (JPG/PNG/BMP/TIFF) uploads with format validation |
| **Field detection** | YOLOv8 via a pluggable `DetectorFactory` — new detector backends can be registered without touching the pipeline |
| **Text recognition** | `PaddleOCREngine` behind a `BaseOCREngine` abstraction (angle classification enabled; engine-swappable by design) |
| **Post-processing** | `TextNormalizer` → `FieldMapper` → `TableBuilder`: cleaning, canonical field mapping, deduplication, missing-value fill, table assembly |
| **Preprocessing** | `ImagePreprocessor` with resize, grayscale, denoise, Gaussian blur, threshold, histogram equalization, sharpen, normalize |
| **ML lifecycle** | Dataset builder with train/val/test split, Albumentations augmentation, YOLO trainer, validator, model registry with versioning, deployment activation |
| **Application** | 9-module Streamlit app: Dashboard, Upload & Process, Dataset Manager, Annotation Tool, Model Training, Model Registry, Deployment, Reports, Settings |
| **Data layer** | SQLite via repository pattern — 10 dedicated repositories over 12 tables (users, datasets, dataset_images, annotations, models, deployments, reports, report_results, settings, audit_logs, system_logs) |
| **Auth & security** | Login/session management, password hashing, role-based authorization and permissions, audit logging |
| **Observability** | Structured logging split across `app.log`, `error.log`, `training.log`, `inference.log` |
| **Exports** | CSV · Excel · JSON per processed report |
| **Quality** | Pytest suites for inference, training, database, and UI (`tests/`) |

---

## 🏗️ Architecture

The codebase (~20,000 lines of Python) follows a strict layered design — each layer only talks to the one below it:

```
┌──────────────────────────────────────────────────────┐
│  UI LAYER          src/ui/  (app_shell, navigation,  │
│                    theme, 12 reusable components)     │
├──────────────────────────────────────────────────────┤
│  PAGE LAYER        src/app/  (9 feature pages)        │
├──────────────────────────────────────────────────────┤
│  SERVICE LAYER     src/services/  (8 services:        │
│                    dataset, annotation, training,     │
│                    model, deployment, report,         │
│                    system, user)                      │
├──────────────────────────────────────────────────────┤
│  REPOSITORY LAYER  src/database/repositories/         │
│                    (10 repositories, base_repository  │
│                    pattern, parameterized queries)    │
├──────────────────────────────────────────────────────┤
│  DATA LAYER        SQLite (12 tables) + file storage  │
│                    (uploads/, datasets/, models/)     │
└──────────────────────────────────────────────────────┘

AI CORE (called by services)   src/core/
  detection/  DetectorFactory · YOLODetector
  ocr/        BaseOCREngine · PaddleOCREngine · RegionExtractor
              TextNormalizer · FieldMapper · TableBuilder
  pipeline/   OCRPipeline (load_active_model → process → export)
  document/   DocumentParser · DocumentAnalyzer
  preprocessing.py · postprocessing.py · model_manager.py
```

### Inference workflow

```
Upload (PDF/image)
  → DocumentParser (PyMuPDF page rasterization)
  → ImagePreprocessor (denoise, threshold, equalize…)
  → YOLODetector (active model from registry)
  → RegionExtractor (crop detected fields)
  → PaddleOCREngine (text + confidence per region)
  → TextNormalizer → FieldMapper → TableBuilder
  → Structured table → review → export CSV/Excel/JSON
```

---

## 📁 Project Structure

```
LabVisionAI/
├── app.py                  # Entry point: config, DB init, theming, page routing
├── config.py               # Central configuration (paths, OCR, detection, training)
├── .env                    # Environment overrides (see Security Notes)
├── requirements.txt
│
├── src/
│   ├── app/                # 9 Streamlit feature pages
│   ├── auth/               # login, sessions, password manager, RBAC
│   ├── config/             # settings, environment, theme config
│   ├── core/               # AI engine (detection, OCR, pipeline, document)
│   ├── database/           # database.py, migrations, models, queries,
│   │   └── repositories/   #   10 repositories (repository pattern)
│   ├── services/           # 8 business-logic services
│   ├── training/           # dataset_builder, augmentation, trainer, validator
│   ├── ui/                 # app shell, navigation, theme manager,
│   │   └── components/     #   cards, charts, datagrid, dialogs, metrics…
│   └── utils/              # logger, cache, validators, image utils, helpers
│
├── database/               # medocr.db (SQLite) + backups/ + migrations/
├── datasets/               # raw / processed / versioned + YOLO exports
├── annotations/            # images / labels / backups
├── trained_models/         # versioned runs (e.g. LabVisionAI_Model_v1.0/)
├── uploads/  reports/  exports/  logs/  runs/
├── assets/                 # logo, icons, fonts, css
└── tests/                  # test_inference, test_training, test_database, test_ui
```

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| UI | Streamlit, Plotly, Matplotlib |
| Detection | Ultralytics YOLOv8 |
| OCR | PaddleOCR + PaddlePaddle |
| Imaging | OpenCV, Pillow, Albumentations |
| Documents | PyMuPDF (PDF), ReportLab |
| Data | Pandas, NumPy, openpyxl |
| Storage | SQLite (repository pattern) |
| Config | python-dotenv, PyYAML |
| Quality | pytest, black |

---

## 🚀 Getting Started

```bash
git clone <repository_url>
cd LabVisionAI

# Virtual environment
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # Linux/macOS

pip install -r requirements.txt

# Run
streamlit run app.py
```

On first launch the app creates all required directories, initializes the SQLite schema via migrations, and seeds the default admin account.

**Default credentials** (change immediately — see Security Notes): `admin` / `admin123`

### Typical first session

1. **Upload & Process** — drop a lab report, run the pipeline, review the extracted table
2. **Dataset Manager / Annotation Tool** — import report images and label fields in YOLO format
3. **Model Training** — build a dataset version, configure epochs/batch/model size, train
4. **Model Registry → Deployment** — register the run, activate it; inference now uses your model
5. **Reports** — browse processing history and export results

---

## 📊 Model Status

`trained_models/LabVisionAI_Model_v1.0/` contains a **pilot training run**: YOLOv8n, 640 px, CPU, early-stopped around epoch 67, trained on a small proof-of-concept dataset (10 Thyrocare report images, single `Patient_Name` class). It validates the end-to-end train → register → deploy → infer loop, **not** production accuracy — the val-set metrics are effectively zero, which is expected at this dataset size.

Production targets: 200+ annotated reports across all 9 field classes (patient info + test table columns), GPU training (Colab works well — weights import cleanly through the Model Registry), and yolov8s or larger.

---

## 🔐 Security Notes

- **Change the default admin password** on first login, or set `ADMIN_USERNAME` / `ADMIN_PASSWORD` in `.env` before first run
- **Never commit `.env`** — it is listed in `.gitignore`; rotate any credentials that were previously committed
- All database access goes through parameterized repository methods; user actions are recorded in `audit_logs`

---

## 🗺️ Roadmap

- **Two-portal split** — separate Customer Portal (upload → results → export only) from the internal Admin/ML platform, mirroring commercial document-AI products
- REST API (FastAPI) for LIS/HIS integration, plus FHIR export
- Expanded training data → multi-class field detection at production accuracy
- Canvas-based (drag-to-draw) annotation
- Batch/async processing queue
- Docker packaging & cloud deployment
- Multi-language OCR

---

## 👤 Author

**Aishwarya Kumar Singh** — Software Engineer

## 📄 License

This project is intended for educational and research purposes.