# 🧠 LabVisionAI

> AI-powered Laboratory Report OCR System using **YOLO + PaddleOCR + Streamlit**

---

## 📌 Overview

LabVisionAI is an end-to-end Optical Character Recognition (OCR) system designed to extract structured information from laboratory reports.

The application combines modern Object Detection (YOLO) with OCR (PaddleOCR) to accurately identify report sections, extract text, organize it into structured tables, and export the results into editable formats.

---

# Features

- 📄 PDF & Image Processing
- 🎯 YOLO-based Object Detection
- 🔍 PaddleOCR Text Recognition
- 📊 Automatic Table Generation
- 📝 Annotation Tool
- 🤖 Custom Model Training
- 📦 Model Registry
- 🚀 Model Deployment
- 📈 Dashboard & Analytics
- 📁 Dataset Management
- 📤 CSV / Excel / JSON Export
- ⚙️ Settings Management
- 🔐 Authentication System

---

# Project Structure

```

LabVisionAI/

app.py
config.py

assets/
annotations/
database/
datasets/
logs/
reports/
trained_models/
uploads/

src/

app/
auth/
config/
core/
database/
services/
training/
ui/
utils/

tests/

```

---

# Technology Stack

## Frontend

- Streamlit

## Backend

- Python

## AI

- YOLO (Ultralytics)
- PaddleOCR

## Image Processing

- OpenCV
- Albumentations

## Database

- SQLite

## Data Processing

- Pandas
- NumPy

---

# Installation

Clone the repository

```bash
git clone <repository_url>
```

Move into the project

```bash
cd LabVisionAI
```

Create virtual environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Run Application

```bash
streamlit run app.py
```

---

# Workflow

```

Upload Report
↓

Document Parsing
↓

Image Preprocessing
↓

YOLO Detection
↓

Region Extraction
↓

PaddleOCR
↓

Text Normalization
↓

Field Mapping
↓

Structured Table
↓

Export

```

---

# Modules

## Dashboard

- Project Overview
- Statistics
- Charts
- Recent Activity

## Upload & Process

- Upload Reports
- OCR Pipeline
- Preview Results

## Dataset Manager

- Import Images
- Export Dataset
- Dataset Statistics

## Annotation

- Create Labels
- Edit Labels
- Save YOLO Annotations

## Model Training

- Prepare Dataset
- Train YOLO
- View Metrics

## Model Registry

- Register Models
- Version Control
- Activate Model

## Deployment

- Deploy Model
- Inference Configuration

## Reports

- OCR Reports
- Export Results

## Settings

- Application Configuration
- Theme
- Database

---

# Supported Formats

Images

- JPG
- JPEG
- PNG
- BMP
- TIFF

Documents

- PDF

Exports

- CSV
- Excel
- JSON

---

# Folder Highlights

```

datasets/
raw/
processed/
versions/

trained_models/
active/
archived/
exported/

reports/
csv/
excel/
json/
pdf/

```

---

# Future Improvements

- Multi-language OCR
- Docker Support
- REST API
- Batch Processing
- Cloud Deployment
- User Management
- Model Benchmarking

---

# Author

**Aishwarya Kumar Singh**

Software Engineer

---

# License

This project is intended for educational and research purposes.