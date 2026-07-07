"""
=========================================================
LabVisionAI
Model Registry

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Manage trained models.
=========================================================
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.services.model_service import model_service
from src.ui.components.datagrid import datagrid
from src.ui.components.footer import footer
from src.ui.components.metrics import metrics
from src.ui.components.navbar import navbar
from src.ui.components.notifications import notifications


class ModelRegistry:
    """Model Registry page."""

    @staticmethod
    def render() -> None:

        navbar.render(
            page_title="Model Registry"
        )

        st.markdown(
            """
Manage all trained AI models used by
LabVisionAI.
"""
        )

        st.divider()

        # -------------------------------------------------
        # Model Statistics
        # -------------------------------------------------

        try:

            statistics = model_service.get_statistics()

        except Exception:

            statistics = {
                "total": 0,
                "active": 0,
                "archived": 0,
                "best_map": 0.0,
            }

        metrics.metric_row(
            [
                {
                    "label": "Total Models",
                    "value": statistics["total"],
                },
                {
                    "label": "Active",
                    "value": statistics["active"],
                },
                {
                    "label": "Archived",
                    "value": statistics["archived"],
                },
                {
                    "label": "Best mAP",
                    "value": f'{statistics["best_map"]:.4f}',
                },
            ]
        )

        st.divider()

        # -------------------------------------------------
        # Model List
        # -------------------------------------------------

        try:
            models = model_service.get_all_models()
            dataframe = pd.DataFrame(models)
            # Rename database columns for display
            if not dataframe.empty:
                dataframe = dataframe.rename(
                    columns={
                        "name": "Name",
                        "version": "Version",
                        "map": "mAP",
                        "precision": "Precision",
                        "recall": "Recall",
                        "epochs": "Epochs",
                        "status": "Status",
                        "created_at": "Created On",
                        "model_path": "Model Path",
                        "is_active": "Active",
                    }
                )

        except Exception:
            dataframe = pd.DataFrame(
                columns=[
                    "Name",
                    "Version",
                    "mAP",
                    "Precision",
                    "Recall",
                    "Epochs",
                    "Status",
                    "Created On",
                ]
            )

        datagrid.show(
            dataframe=dataframe,
            title="Registered Models",
            height=350,
        )

        st.divider()

        # -------------------------------------------------
        # Model Selection
        # -------------------------------------------------

        if dataframe.empty:

            notifications.info(
                "No trained models available."
            )

            footer.render()

            return

        selected_model = st.selectbox(
            "Select Model",
            dataframe["Name"].tolist(),
        )

        st.divider()

        # -------------------------------------------------
        # Model Details
        # -------------------------------------------------

        try:

            details = model_service.get_model_details(
                selected_model
            )

        except Exception:

            details = {}

        st.subheader("Model Details")

        if details:

            left, right = st.columns(2)

            for index, (key, value) in enumerate(
                details.items()
            ):

                if index % 2 == 0:

                    with left:
                        st.write(f"**{key}**")
                        st.write(value)

                else:

                    with right:
                        st.write(f"**{key}**")
                        st.write(value)

        st.divider()

        # -------------------------------------------------
        # Actions
        # -------------------------------------------------

        col1, col2, col3 = st.columns(3)

        with col1:

            if st.button(
                "🚀 Activate",
                use_container_width=True,
            ):

                try:

                    model_service.activate_model(
                        selected_model
                    )

                    notifications.success(
                        "Model activated successfully."
                    )

                    st.rerun()

                except Exception as ex:

                    notifications.error(str(ex))

        with col2:

            if st.button(
                "📦 Archive",
                use_container_width=True,
            ):

                try:

                    model_service.archive_model(
                        selected_model
                    )

                    notifications.success(
                        "Model archived successfully."
                    )

                    st.rerun()

                except Exception as ex:

                    notifications.error(str(ex))

        with col3:

            if st.button(
                "🗑 Delete",
                use_container_width=True,
            ):

                try:

                    model_service.delete_model(
                        selected_model
                    )

                    notifications.success(
                        "Model deleted successfully."
                    )

                    st.rerun()

                except Exception as ex:

                    notifications.error(str(ex))

        footer.render()


model_registry = ModelRegistry()

def show_model_registry():
    model_registry.render()