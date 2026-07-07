"""
=========================================================
LabVisionAI
Dialogs Component

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Reusable dialog components.
=========================================================
"""

from __future__ import annotations

import streamlit as st


class Dialogs:
    """Reusable dialog components."""

    @staticmethod
    def success(
        message: str,
        icon: str = "✅",
    ) -> None:
        """
        Display success dialog.
        """

        st.success(
            f"{icon} {message}"
        )

    @staticmethod
    def error(
        message: str,
        icon: str = "❌",
    ) -> None:
        """
        Display error dialog.
        """

        st.error(
            f"{icon} {message}"
        )

    @staticmethod
    def warning(
        message: str,
        icon: str = "⚠️",
    ) -> None:
        """
        Display warning dialog.
        """

        st.warning(
            f"{icon} {message}"
        )

    @staticmethod
    def info(
        message: str,
        icon: str = "ℹ️",
    ) -> None:
        """
        Display information dialog.
        """

        st.info(
            f"{icon} {message}"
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
    def confirmation(
        message: str,
        key: str = "confirm",
    ) -> bool:
        """
        Display confirmation dialog.

        Returns
        -------
        bool
            True if confirmed.
        """

        st.warning(message)

        col1, col2 = st.columns(2)

        with col1:
            confirm = st.button(
                "✅ Confirm",
                key=f"{key}_yes",
                use_container_width=True,
            )

        with col2:
            st.button(
                "❌ Cancel",
                key=f"{key}_no",
                use_container_width=True,
            )

        return confirm

    @staticmethod
    def delete_confirmation(
        item_name: str,
        key: str,
    ) -> bool:
        """
        Display delete confirmation.
        """

        return Dialogs.confirmation(
            message=f"Are you sure you want to delete '{item_name}'?",
            key=key,
        )

    @staticmethod
    def loading(
        message: str = "Please wait...",
    ):
        """
        Display loading spinner.

        Usage:
            with dialogs.loading("Processing..."):
                ...
        """

        return st.spinner(message)

    @staticmethod
    def divider() -> None:
        """
        Display section divider.
        """

        st.divider()


dialogs = Dialogs()