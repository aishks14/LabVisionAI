"""
=========================================================
LabVisionAI
Database Models

Author  : Aishwarya Kumar Singh
Version : 2.0.0

SQLite Table Definitions
=========================================================
"""

from __future__ import annotations

TABLES = {

    # =====================================================
    # USERS
    # =====================================================

    "users": """
    CREATE TABLE IF NOT EXISTS users
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL,

        full_name TEXT,

        email TEXT,

        role TEXT DEFAULT 'Administrator',

        is_active INTEGER DEFAULT 1,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,

    # =====================================================
    # DATASETS
    # =====================================================

    "datasets": """
    CREATE TABLE IF NOT EXISTS datasets
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT UNIQUE NOT NULL,

        description TEXT,

        version TEXT DEFAULT '1.0.0',

        dataset_path TEXT,

        image_count INTEGER DEFAULT 0,

        annotation_count INTEGER DEFAULT 0,

        status TEXT DEFAULT 'Active',

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,

    # =====================================================
    # DATASET IMAGES
    # =====================================================

    "dataset_images": """
    CREATE TABLE IF NOT EXISTS dataset_images
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        dataset_id INTEGER NOT NULL,

        filename TEXT NOT NULL,

        image_path TEXT NOT NULL,

        split TEXT DEFAULT 'train',

        width INTEGER DEFAULT 0,

        height INTEGER DEFAULT 0,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(dataset_id)
            REFERENCES datasets(id)
            ON DELETE CASCADE
    );
    """,

    # =====================================================
    # ANNOTATIONS
    # =====================================================

    "annotations": """
    CREATE TABLE IF NOT EXISTS annotations
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        dataset_id INTEGER,

        image_id INTEGER,

        image_name TEXT,

        label TEXT,

        confidence REAL,

        bbox_x REAL,

        bbox_y REAL,

        bbox_width REAL,

        bbox_height REAL,

        notes TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(dataset_id)
            REFERENCES datasets(id),

        FOREIGN KEY(image_id)
            REFERENCES dataset_images(id)
    );
    """,

    # =====================================================
    # MODELS
    # =====================================================

    "models": """
    CREATE TABLE IF NOT EXISTS models
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        version TEXT,

        model_path TEXT,

        precision REAL,

        recall REAL,

        map REAL,

        epochs INTEGER,

        status TEXT DEFAULT 'Archived',

        is_active INTEGER DEFAULT 0,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,

    # =====================================================
    # DEPLOYMENTS
    # =====================================================

    "deployments": """
    CREATE TABLE IF NOT EXISTS deployments
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        model_id INTEGER,

        model_name TEXT,

        version TEXT,

        confidence REAL,

        iou REAL,

        status TEXT DEFAULT 'Active',

        deployed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(model_id)
            REFERENCES models(id)
    );
    """,

    # =====================================================
    # REPORTS
    # =====================================================

    "reports": """
    CREATE TABLE IF NOT EXISTS reports
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        report_id TEXT UNIQUE,

        patient_name TEXT,

        report_type TEXT,

        file_name TEXT,

        file_path TEXT,

        status TEXT,

        accuracy REAL,

        processing_time REAL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,

    # =====================================================
    # REPORT RESULTS
    # =====================================================

    "report_results": """
    CREATE TABLE IF NOT EXISTS report_results
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        report_id TEXT,

        field_name TEXT,

        field_value TEXT,

        confidence REAL,

        FOREIGN KEY(report_id)
            REFERENCES reports(report_id)
    );
    """,

    # =====================================================
    # SETTINGS
    # =====================================================

    "settings": """
    CREATE TABLE IF NOT EXISTS settings
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        setting_key TEXT UNIQUE,

        setting_value TEXT,

        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,

    # =====================================================
    # AUDIT LOGS
    # =====================================================

    "audit_logs": """
    CREATE TABLE IF NOT EXISTS audit_logs
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT,

        action TEXT,

        entity TEXT,

        entity_id TEXT,

        remarks TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,

    # =====================================================
    # SYSTEM LOGS
    # =====================================================

    "system_logs": """
    CREATE TABLE IF NOT EXISTS system_logs
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        log_level TEXT,

        source TEXT,

        message TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
}


def get_tables() -> dict:
    """
    Return all table definitions.
    """
    return TABLES