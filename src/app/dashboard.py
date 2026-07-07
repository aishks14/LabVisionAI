"""
=========================================================
LabVisionAI
Dashboard

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Application Dashboard
=========================================================
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.core.model_manager import model_manager
from src.services.dataset_service import dataset_service
from src.services.deployment_service import deployment_service
from src.services.training_service import training_service
from src.ui.components.cards import cards
from src.ui.components.charts import charts
from src.ui.components.datagrid import datagrid
from src.ui.components.footer import footer
from src.ui.components.metrics import metrics
from src.ui.components.navbar import navbar
from src.ui.components.notifications import notifications


class Dashboard:
    """Dashboard page."""

    @staticmethod
    def render() -> None:

        navbar.render(
            page_title="Dashboard"
        )

        st.title(
            "LabVisionAI Dashboard"
        )

        st.markdown(
            """
Welcome to **LabVisionAI**.

Monitor datasets, annotations, AI models,
OCR processing, deployments and system health
from one unified dashboard.
"""
        )

        st.divider()

        # -------------------------------------------------
        # Load Dashboard Data
        # -------------------------------------------------

        try:

            training_statistics = (
                training_service.statistics()
            )

        except Exception:

            training_statistics = {}

        try:

            deployment_statistics = (
                deployment_service.get_statistics()
            )

        except Exception:

            deployment_statistics = {}

        try:

            deployment_summary = (
                deployment_service.summary()
            )

        except Exception:

            deployment_summary = {
                "deployed": False,
            }

        try:

            pipeline_health = (
                model_manager.status()
            )

        except Exception:

            pipeline_health = {}

        try:

            datasets = (
                dataset_service.get_all()
            )

        except Exception:

            datasets = []

        # -------------------------------------------------
        # KPI Cards
        # -------------------------------------------------

        total_datasets = len(
            datasets
        )

        total_models = training_statistics.get(
            "total_models",
            0,
        )

        active_models = deployment_statistics.get(
            "active",
            0,
        )

        total_deployments = deployment_statistics.get(
            "total",
            0,
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            cards.metric_card(
                title="Datasets",
                value=str(
                    total_datasets
                ),
                subtitle="Registered",
                icon="🗂️",
            )

        with col2:

            cards.metric_card(
                title="Models",
                value=str(
                    total_models
                ),
                subtitle="Trained",
                icon="🧠",
            )

        with col3:

            cards.metric_card(
                title="Deployments",
                value=str(
                    total_deployments
                ),
                subtitle="Total",
                icon="🚀",
            )

        with col4:

            cards.metric_card(
                title="Active Models",
                value=str(
                    active_models
                ),
                subtitle="Running",
                icon="✅",
            )

        st.divider()

        # -------------------------------------------------
        # Processing Metrics
        # -------------------------------------------------

        metrics.processing_metrics(
            reports_processed=training_statistics.get(
                "reports_processed",
                0,
            ),
            average_time=training_statistics.get(
                "average_processing_time",
                0,
            ),
            accuracy=training_statistics.get(
                "average_accuracy",
                0,
            ),
            failed_reports=training_statistics.get(
                "failed_reports",
                0,
            ),
        )

        st.divider()

        # -------------------------------------------------
        # Deployment Status
        # -------------------------------------------------

        st.subheader(
            "Deployment Status"
        )

        if deployment_summary.get(
            "deployed",
            False,
        ):

            notifications.success(
                "A model is currently deployed."
            )

        else:

            notifications.warning(
                "No active deployment."
            )
            
        summary_col1, summary_col2 = st.columns(2)

        with summary_col1:

            deployment_df = pd.DataFrame(
                {
                    "Property": [
                        "Status",
                        "Model",
                        "Version",
                        "Confidence",
                        "IoU",
                    ],
                    "Value": [
                        (
                            "Active"
                            if deployment_summary.get(
                                "deployed",
                                False,
                            )
                            else "Inactive"
                        ),
                        deployment_summary.get(
                            "model_name",
                            "--",
                        ),
                        deployment_summary.get(
                            "version",
                            "--",
                        ),
                        deployment_summary.get(
                            "confidence",
                            "--",
                        ),
                        deployment_summary.get(
                            "iou",
                            "--",
                        ),
                    ],
                }
            )

            datagrid.show(
                dataframe=deployment_df,
                title="Deployment Summary",
                height=220,
            )

        with summary_col2:

            pipeline_df = pd.DataFrame(
                {
                    "Component": [
                        "YOLO Model",
                        "Detector",
                        "OCR Engine",
                        "Pipeline",
                    ],
                    "Status": [
                        (
                            "Loaded"
                            if pipeline_health.get(
                                "model_loaded",
                                False,
                            )
                            else "Not Loaded"
                        ),
                        (
                            "Loaded"
                            if pipeline_health.get(
                                "detector_loaded",
                                False,
                            )
                            else "Not Loaded"
                        ),
                        (
                            "Loaded"
                            if pipeline_health.get(
                                "ocr_loaded",
                                False,
                            )
                            else "Not Loaded"
                        ),
                        (
                            "Ready"
                            if pipeline_health.get(
                                "ready",
                                False,
                            )
                            else "Not Ready"
                        ),
                    ],
                }
            )

            datagrid.show(
                dataframe=pipeline_df,
                title="Pipeline Health",
                height=220,
            )

        st.divider()

        # -------------------------------------------------
        # Charts
        # -------------------------------------------------

        chart_left, chart_right = st.columns([2, 1])

        with chart_left:

            history = (
                training_service.get_training_history()
            )

            if history:

                training_df = pd.DataFrame(
                    history
                )

                if (
                    "created_at"
                    in training_df.columns
                    and "precision"
                    in training_df.columns
                ):

                    charts.line_chart(
                        data=training_df,
                        x="created_at",
                        y="precision",
                        title="Training Precision",
                    )

                else:

                    st.info(
                        "Training history is available but cannot be charted."
                    )

            else:

                st.info(
                    "No training history available."
                )

        with chart_right:

            deployment_chart = pd.DataFrame(
                {
                    "Status": [
                        "Active",
                        "Inactive",
                    ],
                    "Count": [
                        deployment_statistics.get(
                            "active",
                            0,
                        ),
                        deployment_statistics.get(
                            "inactive",
                            0,
                        ),
                    ],
                }
            )

            charts.pie_chart(
                data=deployment_chart,
                names="Status",
                values="Count",
                title="Deployment Status",
            )

        st.divider()

        # -------------------------------------------------
        # Recent Models
        # -------------------------------------------------

        st.subheader(
            "Recent Models"
        )

        model_history = (
            training_service.get_training_history()
        )

        if model_history:

            model_df = pd.DataFrame(
                model_history
            )

            datagrid.show(
                dataframe=model_df.head(
                    10
                ),
                title="Recently Trained Models",
                height=260,
            )

        else:

            st.info(
                "No trained models available."
            )

        st.divider()
        
        # -------------------------------------------------
        # Recent Deployments
        # -------------------------------------------------

        st.subheader(
            "Recent Deployments"
        )

        deployment_history = (
            deployment_service.get_history()
        )

        if deployment_history:

            deployment_df = pd.DataFrame(
                deployment_history
            )

            datagrid.show(
                dataframe=deployment_df.head(
                    10
                ),
                title="Deployment History",
                height=260,
            )

        else:

            st.info(
                "No deployment history available."
            )

        st.divider()

        # -------------------------------------------------
        # Quick Actions
        # -------------------------------------------------

        st.subheader(
            "Quick Actions"
        )

        action1, action2, action3 = st.columns(3)

        with action1:

            if st.button(
                "📤 Upload & Process",
                use_container_width=True,
            ):

                st.switch_page(
                    "src/app/upload_process.py"
                )

        with action2:

            if st.button(
                "🧠 Train Model",
                use_container_width=True,
            ):

                st.switch_page(
                    "src/app/model_training.py"
                )

        with action3:

            if st.button(
                "🚀 Deploy Model",
                use_container_width=True,
            ):

                st.switch_page(
                    "src/app/deployment.py"
                )

        action4, action5, action6 = st.columns(3)

        with action4:

            if st.button(
                "🗂 Dataset Manager",
                use_container_width=True,
            ):

                st.switch_page(
                    "src/app/dataset_manager.py"
                )

        with action5:

            if st.button(
                "📊 Reports",
                use_container_width=True,
            ):

                st.switch_page(
                    "src/app/reports.py"
                )

        with action6:

            if st.button(
                "⚙ System Settings",
                use_container_width=True,
            ):

                st.switch_page(
                    "src/app/settings.py"
                )

        st.divider()

        # -------------------------------------------------
        # System Summary
        # -------------------------------------------------

        st.subheader(
            "System Summary"
        )

        summary = {
            "Datasets": total_datasets,
            "Trained Models": total_models,
            "Total Deployments": total_deployments,
            "Active Deployment": (
                deployment_summary.get(
                    "model_name",
                    "None",
                )
                if deployment_summary.get(
                    "deployed",
                    False,
                )
                else "None"
            ),
            "Pipeline Ready": (
                "Yes"
                if pipeline_health.get(
                    "ready",
                    False,
                )
                else "No"
            ),
        }

        summary_df = pd.DataFrame(
            list(summary.items()),
            columns=[
                "Metric",
                "Value",
            ],
        )

        datagrid.show(
            dataframe=summary_df,
            title="Environment Overview",
            height=220,
        )

        footer.render()


dashboard = Dashboard()


def show_dashboard():

    dashboard.render()


__all__ = [
    "Dashboard",
    "dashboard",
    "show_dashboard",
]