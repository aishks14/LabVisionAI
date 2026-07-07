"""
=========================================================
LabVisionAI
Deployment

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Deploy and manage active OCR models.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from src.services.deployment_service import (
    deployment_service,
)

from src.services.model_service import (
    model_service,
)

from src.ui.components.datagrid import (
    datagrid,
)

from src.ui.components.footer import (
    footer,
)

from src.ui.components.metrics import (
    metrics,
)

from src.ui.components.navbar import (
    navbar,
)

from src.ui.components.notifications import (
    notifications,
)

from src.ui.components.progress import (
    progress,
)


class Deployment:
    """Deployment page."""

    @staticmethod
    def render() -> None:

        navbar.render(
            page_title="Deployment"
        )

        st.title(
            "Model Deployment"
        )

        st.markdown(
            """
Deploy trained YOLO OCR models for
production inference.

Configure deployment settings,
export trained models and benchmark
their performance.
"""
        )

        st.divider()

        # -------------------------------------------------
        # Statistics
        # -------------------------------------------------

        try:

            statistics = (
                deployment_service.get_statistics()
            )

        except Exception:

            statistics = {
                "total": 0,
                "active": 0,
                "inactive": 0,
            }

        metrics.metric_row(
            [
                {
                    "label": "Total Deployments",
                    "value": statistics.get(
                        "total",
                        0,
                    ),
                },
                {
                    "label": "Active",
                    "value": statistics.get(
                        "active",
                        0,
                    ),
                },
                {
                    "label": "Inactive",
                    "value": statistics.get(
                        "inactive",
                        0,
                    ),
                },
            ]
        )

        st.divider()

        # -------------------------------------------------
        # Available Models
        # -------------------------------------------------

        try:

            models = (
                deployment_service.get_models()
            )

        except Exception:

            models = []

        if not models:

            notifications.warning(
                "No trained models available."
            )

            footer.render()

            return

        dataframe = pd.DataFrame(
            models
        )

        datagrid.show(
            dataframe=dataframe,
            title="Available Models",
            height=260,
        )

        st.divider()

        model_names = sorted(
            dataframe["name"].tolist()
        )

        selected_model = st.selectbox(
            "Select Model",
            model_names,
        )

        left, right = st.columns(2)

        with left:

            confidence = st.slider(
                "Confidence Threshold",
                0.10,
                1.00,
                0.50,
                0.05,
            )

        with right:

            iou = st.slider(
                "IoU Threshold",
                0.10,
                1.00,
                0.45,
                0.05,
            )

        st.divider()

        # -------------------------------------------------
        # Deployment Configuration
        # -------------------------------------------------

        with st.expander(
            "Deployment Configuration",
            expanded=False,
        ):

            export_format = st.selectbox(
                "Export Format",
                [
                    "onnx",
                    "torchscript",
                    "openvino",
                    "engine",
                ],
            )

            benchmark_image = st.text_input(
                "Benchmark Image",
                value="",
            )

        st.divider()
        
        # -------------------------------------------------
        # Active Deployment
        # -------------------------------------------------

        active = deployment_service.get_active_deployment()

        if active:

            st.success(
                "An active deployment is currently running."
            )

            summary = deployment_service.summary()

            left, right = st.columns(2)

            with left:

                st.text_input(
                    "Model",
                    value=summary.get(
                        "model_name",
                        "",
                    ),
                    disabled=True,
                )

                st.text_input(
                    "Version",
                    value=summary.get(
                        "version",
                        "",
                    ),
                    disabled=True,
                )

            with right:

                st.text_input(
                    "Confidence",
                    value=str(
                        summary.get(
                            "confidence",
                            0.50,
                        )
                    ),
                    disabled=True,
                )

                st.text_input(
                    "IoU",
                    value=str(
                        summary.get(
                            "iou",
                            0.45,
                        )
                    ),
                    disabled=True,
                )

        else:

            st.info(
                "No active deployment."
            )

        st.divider()

        # -------------------------------------------------
        # Deployment Actions
        # -------------------------------------------------

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            if st.button(
                "🚀 Deploy",
                use_container_width=True,
            ):

                try:
                    with progress.spinner(
                        "Deploying model..."
                    ):

                        deployment_service.deploy_model(
                            model_name=selected_model,
                            confidence=confidence,
                            iou=iou,
                        )

                    notifications.success(
                        "Model deployed successfully."
                    )

                    st.rerun()

                except Exception as ex:
                    notifications.error(
                        str(ex)
                    )

        with col2:
            if st.button(
                "⏹ Stop",
                use_container_width=True,
            ):

                try:
                    deployment_service.stop_deployment()
                    notifications.success(
                        "Deployment stopped."
                    )

                    st.rerun()

                except Exception as ex:

                    notifications.error(
                        str(ex)
                    )

        with col3:
            if st.button(
                "📦 Export",
                use_container_width=True,
            ):

                try:
                    exported = (
                        deployment_service.export_model(
                            export_format
                        )
                    )

                    notifications.success(
                        f"Model exported successfully.\n\n{exported}"
                    )

                except Exception as ex:
                    notifications.error(
                        str(ex)
                    )

        with col4:
            if st.button(
                "🔄 Refresh",
                use_container_width=True,
            ):

                st.rerun()

        st.divider()

        # -------------------------------------------------
        # Benchmark
        # -------------------------------------------------

        st.subheader(
            "Inference Benchmark"
        )

        if st.button(
            "Run Benchmark",
            use_container_width=True,
        ):

            try:
                if not benchmark_image.strip():
                    raise ValueError(
                        "Please provide a benchmark image."
                    )

                benchmark = (
                    deployment_service.benchmark(
                        benchmark_image
                    )
                )

                metrics.metric_row(
                    [
                        {
                            "label": "Preprocess",
                            "value": f"{benchmark['preprocess_ms']:.2f} ms",
                        },
                        {
                            "label": "Inference",
                            "value": f"{benchmark['inference_ms']:.2f} ms",
                        },
                        {
                            "label": "Postprocess",
                            "value": f"{benchmark['postprocess_ms']:.2f} ms",
                        },
                        {
                            "label": "Total",
                            "value": f"{benchmark['total_ms']:.2f} ms",
                        },
                    ]
                )

            except Exception as ex:
                notifications.error(
                    str(ex)
                )
        st.divider()
        
        # -------------------------------------------------
        # Deployment Validation
        # -------------------------------------------------

        st.subheader(
            "Deployment Validation"
        )

        try:

            validation = (
                deployment_service.validate_deployment()
            )

            if validation.get(
                "valid",
                False,
            ):

                notifications.success(
                    "Deployment is valid."
                )

                validation_summary = {
                    "Model":
                        validation.get(
                            "model_name",
                            "",
                        ),
                    "Version":
                        validation.get(
                            "version",
                            "",
                        ),
                    "Weights":
                        validation.get(
                            "model_path",
                            "",
                        ),
                }

                validation_df = pd.DataFrame(
                    list(
                        validation_summary.items()
                    ),
                    columns=[
                        "Property",
                        "Value",
                    ],
                )

                datagrid.show(
                    dataframe=validation_df,
                    height=180,
                )

            else:

                notifications.warning(
                    validation.get(
                        "message",
                        "No deployment found.",
                    )
                )

        except Exception as ex:

            notifications.error(
                str(ex)
            )

        st.divider()

        # -------------------------------------------------
        # Deployment History
        # -------------------------------------------------

        st.subheader(
            "Deployment History"
        )

        try:
            history = (
                deployment_service.get_history()
            )

            history_df = pd.DataFrame(
                history
            )

        except Exception:
            history_df = pd.DataFrame()

        if history_df.empty:
            st.info(
                "No deployment history available."
            )

        else:
            datagrid.show(
                dataframe=history_df,
                height=320,
            )

        st.divider()
        footer.render()

deployment = Deployment()

def show_deployment():

    deployment.render()