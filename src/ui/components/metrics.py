"""
=========================================================
LabVisionAI
Metrics Component

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Reusable KPI metric components.
=========================================================
"""

from __future__ import annotations

from typing import Optional

import streamlit as st


class Metrics:
    """Reusable KPI metrics."""

    @staticmethod
    def metric(
        label: str,
        value,
        delta: Optional[str] = None,
        help_text: Optional[str] = None,
    ) -> None:
        """
        Display a KPI metric.
        """

        st.metric(
            label=label,
            value=value,
            delta=delta,
            help=help_text,
        )

    @staticmethod
    def metric_row(metrics: list[dict]) -> None:
        """
        Display multiple metrics in a single row.

        Example
        -------
        [
            {
                "label": "Reports",
                "value": 250
            },
            {
                "label": "Accuracy",
                "value": "98.5%",
                "delta": "+0.5%"
            }
        ]
        """

        if not metrics:
            return

        columns = st.columns(len(metrics))

        for column, item in zip(columns, metrics):

            with column:

                st.metric(
                    label=item.get("label", ""),
                    value=item.get("value", ""),
                    delta=item.get("delta"),
                    help=item.get("help"),
                )

    @staticmethod
    def processing_metrics(
        reports_processed: int,
        average_time: float,
        accuracy: float,
        failed_reports: int,
    ) -> None:
        """
        Display OCR processing metrics.
        """

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Reports Processed",
                reports_processed,
            )

        with col2:
            st.metric(
                "Average Time",
                f"{average_time:.2f} sec",
            )

        with col3:
            st.metric(
                "OCR Accuracy",
                f"{accuracy:.2f}%",
            )

        with col4:
            st.metric(
                "Failed Reports",
                failed_reports,
            )

    @staticmethod
    def training_metrics(
        epochs: int,
        map_score: float,
        precision: float,
        recall: float,
    ) -> None:
        """
        Display model training metrics.
        """

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Epochs",
                epochs,
            )

        with col2:
            st.metric(
                "mAP",
                f"{map_score:.4f}",
            )

        with col3:
            st.metric(
                "Precision",
                f"{precision:.2f}%",
            )

        with col4:
            st.metric(
                "Recall",
                f"{recall:.2f}%",
            )

    @staticmethod
    def dataset_metrics(
        images: int,
        annotations: int,
        train_images: int,
        validation_images: int,
    ) -> None:
        """
        Display dataset metrics.
        """

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Images",
                images,
            )

        with col2:
            st.metric(
                "Annotations",
                annotations,
            )

        with col3:
            st.metric(
                "Training",
                train_images,
            )

        with col4:
            st.metric(
                "Validation",
                validation_images,
            )


metrics = Metrics()