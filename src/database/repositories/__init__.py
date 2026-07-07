"""
=========================================================
LabVisionAI
Repositories Package

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Exports all repository singletons.
=========================================================
"""

from .annotation_repository import annotation_repository
from .audit_repository import audit_repository
from .dataset_repository import dataset_repository
from .deployment_repository import deployment_repository
from .model_repository import model_repository
from .report_repository import report_repository
from .system_repository import system_repository
from .user_repository import user_repository

__all__ = [
    "annotation_repository",
    "audit_repository",
    "dataset_repository",
    "deployment_repository",
    "model_repository",
    "report_repository",
    "system_repository",
    "user_repository",
]