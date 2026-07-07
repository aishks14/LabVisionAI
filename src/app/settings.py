"""
=========================================================
LabVisionAI
Settings

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Application settings.
=========================================================
"""

from __future__ import annotations

import streamlit as st

from src.services.system_service import system_service
from src.ui.components.footer import footer
from src.ui.components.navbar import navbar
from src.ui.components.notifications import notifications


class Settings:
    """Application Settings."""

    @staticmethod
    def render() -> None:

        navbar.render(
            page_title="Settings"
        )

        st.markdown(
            """
Configure LabVisionAI application settings.
"""
        )

        st.divider()

        # ==================================================
        # General Settings
        # ==================================================

        st.subheader("General")

        application_name = st.text_input(
            "Application Name",
            value="LabVisionAI",
        )

        organization = st.text_input(
            "Organization",
            value="LabVisionAI",
        )

        environment = st.selectbox(
            "Environment",
            [
                "Development",
                "Testing",
                "Production",
            ],
        )

        st.divider()

        # ==================================================
        # OCR Settings
        # ==================================================

        st.subheader("OCR")

        ocr_engine = st.selectbox(
            "OCR Engine",
            [
                "PaddleOCR",
                "Tesseract",
            ],
        )

        confidence_threshold = st.slider(
            "Confidence Threshold",
            0.0,
            1.0,
            0.50,
            0.05,
        )

        st.divider()

        # ==================================================
        # Detection Settings
        # ==================================================

        st.subheader("Detection")

        detector = st.selectbox(
            "Detector",
            [
                "YOLO",
            ],
        )

        iou_threshold = st.slider(
            "IoU Threshold",
            0.0,
            1.0,
            0.45,
            0.05,
        )

        st.divider()

        # ==================================================
        # User Interface
        # ==================================================

        st.subheader("User Interface")

        theme = st.selectbox(
            "Theme",
            [
                "Light",
                "Dark",
            ],
        )

        show_notifications = st.checkbox(
            "Enable Notifications",
            value=True,
        )

        st.divider()

        # ==================================================
        # Logging
        # ==================================================

        st.subheader("Logging")

        log_level = st.selectbox(
            "Log Level",
            [
                "DEBUG",
                "INFO",
                "WARNING",
                "ERROR",
            ],
        )

        st.divider()

        # ==================================================
        # Save Settings
        # ==================================================

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "💾 Save Settings",
                use_container_width=True,
            ):

                try:

                    system_service.save_settings(
                        {
                            "application_name": application_name,
                            "organization": organization,
                            "environment": environment,
                            "ocr_engine": ocr_engine,
                            "confidence_threshold": confidence_threshold,
                            "detector": detector,
                            "iou_threshold": iou_threshold,
                            "theme": theme,
                            "show_notifications": show_notifications,
                            "log_level": log_level,
                        }
                    )

                    notifications.success(
                        "Settings saved successfully."
                    )

                except Exception as ex:

                    notifications.error(
                        str(ex)
                    )

        with col2:

            if st.button(
                "🔄 Reset",
                use_container_width=True,
            ):

                st.rerun()

        st.divider()

        # ==================================================
        # System Information
        # ==================================================

        st.subheader("System Information")

        try:

            information = system_service.get_system_information()

        except Exception:

            information = {
                "Application": "LabVisionAI",
                "Version": "1.0.0",
                "Database": "SQLite",
                "OCR Engine": "PaddleOCR",
                "Detector": "YOLO",
                "Status": "Ready",
            }

        for key, value in information.items():

            left, right = st.columns([2, 4])

            with left:
                st.write(f"**{key}**")

            with right:
                st.write(value)

        footer.render()


settings = Settings()

def show_settings():
    settings.render()