"""
=========================================================
LabVisionAI
Progress Component

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Reusable progress indicators.
=========================================================
"""

from __future__ import annotations

import time

import streamlit as st


class Progress:
    """Reusable progress components."""

    @staticmethod
    def bar(
        value: float,
        text: str = "",
    ):
        """
        Display a progress bar.

        Parameters
        ----------
        value : float
            Progress between 0.0 and 1.0
        text : str
            Progress message
        """

        value = max(0.0, min(1.0, value))

        return st.progress(
            value=value,
            text=text,
        )

    @staticmethod
    def status(
        label: str,
        state: str = "running",
    ):
        """
        Display status indicator.

        States:
            running
            complete
            error
        """

        state = state.lower()

        if state == "complete":
            st.success(f"✅ {label}")

        elif state == "error":
            st.error(f"❌ {label}")

        else:
            st.info(f"⏳ {label}")

    @staticmethod
    def spinner(
        message: str = "Processing..."
    ):
        """
        Display spinner.

        Usage:
            with progress.spinner():
                ...
        """

        return st.spinner(message)

    @staticmethod
    def percentage(
        current: int,
        total: int,
        text: str = "",
    ):
        """
        Display percentage progress.
        """

        if total <= 0:
            total = 1

        value = current / total

        return st.progress(
            value=min(value, 1.0),
            text=f"{text} ({current}/{total})",
        )

    @staticmethod
    def simulated(
        seconds: int = 3,
        message: str = "Processing..."
    ):
        """
        Simulate progress.

        Useful during development.
        """

        progress_bar = st.progress(
            0,
            text=message,
        )

        for i in range(101):

            progress_bar.progress(
                i / 100,
                text=f"{message} ({i}%)",
            )

            time.sleep(seconds / 100)

        progress_bar.empty()

    @staticmethod
    def training(
        epoch: int,
        total_epochs: int,
    ):
        """
        Display training progress.
        """

        return Progress.percentage(
            current=epoch,
            total=total_epochs,
            text="Training Model",
        )

    @staticmethod
    def inference(
        processed: int,
        total: int,
    ):
        """
        Display OCR processing progress.
        """

        return Progress.percentage(
            current=processed,
            total=total,
            text="Processing Reports",
        )

    @staticmethod
    def upload(
        uploaded: int,
        total: int,
    ):
        """
        Display upload progress.
        """

        return Progress.percentage(
            current=uploaded,
            total=total,
            text="Uploading Files",
        )


progress = Progress()