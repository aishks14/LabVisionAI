"""
=========================================================
LabVisionAI
Notifications Component

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Reusable notification component.
=========================================================
"""

from __future__ import annotations

import streamlit as st


class Notifications:
    """Application notifications."""

    @staticmethod
    def success(
        message: str,
        icon: str = "✅",
    ) -> None:
        """
        Display success notification.
        """

        st.success(
            message,
            icon=icon,
        )

    @staticmethod
    def error(
        message: str,
        icon: str = "❌",
    ) -> None:
        """
        Display error notification.
        """

        st.error(
            message,
            icon=icon,
        )

    @staticmethod
    def warning(
        message: str,
        icon: str = "⚠️",
    ) -> None:
        """
        Display warning notification.
        """

        st.warning(
            message,
            icon=icon,
        )

    @staticmethod
    def info(
        message: str,
        icon: str = "ℹ️",
    ) -> None:
        """
        Display information notification.
        """

        st.info(
            message,
            icon=icon,
        )

    @staticmethod
    def toast(
        message: str,
        icon: str = "🔔",
    ) -> None:
        """
        Display toast notification.
        """

        st.toast(
            message,
            icon=icon,
        )

    @staticmethod
    def exception(
        exception: Exception,
    ) -> None:
        """
        Display exception details.
        """

        st.exception(exception)

    @staticmethod
    def processing(
        message: str = "Processing...",
    ):
        """
        Display processing spinner.

        Usage:
            with notifications.processing():
                ...
        """

        return st.spinner(message)

    @staticmethod
    def completed(
        message: str = "Operation completed successfully.",
    ) -> None:
        """
        Display completion message.
        """

        Notifications.success(message)

    @staticmethod
    def failed(
        message: str = "Operation failed.",
    ) -> None:
        """
        Display failure message.
        """

        Notifications.error(message)

    @staticmethod
    def no_data(
        message: str = "No data available.",
    ) -> None:
        """
        Display no data message.
        """

        st.info(
            message,
            icon="📄",
        )


notifications = Notifications()