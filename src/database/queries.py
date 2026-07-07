"""
=========================================================
LabVisionAI
Database Queries

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Centralized SQL queries.
=========================================================
"""

from __future__ import annotations


class Queries:
    """Reusable SQL queries."""

    # =====================================================
    # USERS
    # =====================================================

    CREATE_USER = """
    INSERT INTO users
    (
        username,
        password,
        full_name,
        email,
        role
    )
    VALUES (?, ?, ?, ?, ?)
    """

    GET_USER_BY_ID = """
    SELECT *
    FROM users
    WHERE id = ?
    """

    GET_USER_BY_USERNAME = """
    SELECT *
    FROM users
    WHERE username = ?
    """

    GET_ALL_USERS = """
    SELECT *
    FROM users
    ORDER BY full_name
    """

    DELETE_USER = """
    DELETE
    FROM users
    WHERE id = ?
    """

    # =====================================================
    # DATASETS
    # =====================================================

    CREATE_DATASET = """
    INSERT INTO datasets
    (
        name,
        description,
        dataset_path,
        version
    )
    VALUES (?, ?, ?, ?)
    """

    GET_ALL_DATASETS = """
    SELECT *
    FROM datasets
    ORDER BY created_at DESC
    """

    GET_DATASET_BY_ID = """
    SELECT *
    FROM datasets
    WHERE id = ?
    """

    GET_DATASET_BY_NAME = """
    SELECT *
    FROM datasets
    WHERE name = ?
    """

    DELETE_DATASET = """
    DELETE
    FROM datasets
    WHERE id = ?
    """

    # =====================================================
    # ANNOTATIONS
    # =====================================================

    CREATE_ANNOTATION = """
    INSERT INTO annotations
    (
        dataset_id,
        image_name,
        label,
        confidence,
        bbox_x,
        bbox_y,
        bbox_width,
        bbox_height,
        notes
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    GET_ANNOTATIONS = """
    SELECT *
    FROM annotations
    WHERE image_name = ?
    """

    DELETE_ANNOTATION = """
    DELETE
    FROM annotations
    WHERE id = ?
    """

    # =====================================================
    # MODELS
    # =====================================================

    CREATE_MODEL = """
    INSERT INTO models
    (
        name,
        version,
        model_path,
        precision,
        recall,
        map,
        epochs
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """

    GET_ALL_MODELS = """
    SELECT *
    FROM models
    ORDER BY created_at DESC
    """

    GET_MODEL_BY_NAME = """
    SELECT *
    FROM models
    WHERE name = ?
    """

    GET_ACTIVE_MODEL = """
    SELECT *
    FROM models
    WHERE is_active = 1
    LIMIT 1
    """

    DELETE_MODEL = """
    DELETE
    FROM models
    WHERE name = ?
    """

    # =====================================================
    # DEPLOYMENTS
    # =====================================================

    CREATE_DEPLOYMENT = """
    INSERT INTO deployments
    (
        model_name,
        version,
        confidence,
        iou,
        status
    )
    VALUES (?, ?, ?, ?, ?)
    """

    GET_DEPLOYMENTS = """
    SELECT *
    FROM deployments
    ORDER BY deployed_at DESC
    """

    # =====================================================
    # REPORTS
    # =====================================================

    CREATE_REPORT = """
    INSERT INTO reports
    (
        report_id,
        patient_name,
        report_type,
        file_name,
        file_path,
        status,
        accuracy,
        processing_time
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """

    GET_ALL_REPORTS = """
    SELECT *
    FROM reports
    ORDER BY created_at DESC
    """

    GET_REPORT = """
    SELECT *
    FROM reports
    WHERE report_id = ?
    """

    DELETE_REPORT = """
    DELETE
    FROM reports
    WHERE report_id = ?
    """

    # =====================================================
    # SETTINGS
    # =====================================================

    GET_SETTINGS = """
    SELECT *
    FROM settings
    """

    UPSERT_SETTING = """
    INSERT OR REPLACE INTO settings
    (
        setting_key,
        setting_value
    )
    VALUES (?, ?)
    """

    # =====================================================
    # SYSTEM LOGS
    # =====================================================

    INSERT_LOG = """
    INSERT INTO system_logs
    (
        log_level,
        source,
        message
    )
    VALUES (?, ?, ?)
    """

    GET_LOGS = """
    SELECT *
    FROM system_logs
    ORDER BY created_at DESC
    LIMIT ?
    """

    CLEAR_LOGS = """
    DELETE
    FROM system_logs
    """

    # =====================================================
    # AUDIT LOGS
    # =====================================================

    INSERT_AUDIT = """
    INSERT INTO audit_logs
    (
        username,
        action,
        entity,
        entity_id,
        remarks
    )
    VALUES (?, ?, ?, ?, ?)
    """

    GET_AUDIT = """
    SELECT *
    FROM audit_logs
    ORDER BY created_at DESC
    """

    # =====================================================
    # STATISTICS
    # =====================================================

    DATASET_COUNT = """
    SELECT COUNT(*) AS total
    FROM datasets
    """

    MODEL_COUNT = """
    SELECT COUNT(*) AS total
    FROM models
    """

    REPORT_COUNT = """
    SELECT COUNT(*) AS total
    FROM reports
    """

    USER_COUNT = """
    SELECT COUNT(*) AS total
    FROM users
    """

    ANNOTATION_COUNT = """
    SELECT COUNT(*) AS total
    FROM annotations
    """