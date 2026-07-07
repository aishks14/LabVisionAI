"""
=========================================================
LabVisionAI
Application Shell

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Centralized session state initialization.
=========================================================
"""

from __future__ import annotations

import streamlit as st

from src.utils.constants import (
    THEME_LIGHT,
)


class AppShell:
    """Application shell."""

    @staticmethod
    def initialize() -> None:
        """
        Initialize Streamlit session state.
        """

        defaults = {

            # Authentication
            "authenticated": False,
            "current_user": None,
            "user_role": None,

            # Navigation
            "current_page": "Dashboard",

            # Theme
            "theme": THEME_LIGHT,

            # OCR
            "last_result": None,
            "uploaded_file": None,

            # Dataset
            "selected_dataset": None,

            # Models
            "selected_model": None,

            # Deployment
            "selected_deployment": None,

            # Notifications
            "notifications": [],

            # UI
            "sidebar_expanded": True,

        }

        for key, value in defaults.items():

            if key not in st.session_state:

                st.session_state[key] = value


# Singleton
app_shell = AppShell()


# =====================================================
# Compatibility Wrapper
# =====================================================

def initialize_session() -> None:
    """
    Initialize application session.

    Compatibility wrapper for:

        from src.ui.app_shell import initialize_session
    """

    app_shell.initialize()


__all__ = [
    "AppShell",
    "app_shell",
    "initialize_session",
]