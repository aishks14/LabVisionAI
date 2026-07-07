"""
=========================================================
LabVisionAI
Dataset Manager

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Professional Dataset Manager
=========================================================
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.services.dataset_service import dataset_service
from src.ui.components.footer import footer
from src.ui.components.metrics import metrics
from src.ui.components.navbar import navbar
from src.ui.components.notifications import notifications
from src.ui.components.uploader import uploader


class DatasetManager:
    """Dataset Manager"""

    @staticmethod
    def render():

        navbar.render(
            page_title="Dataset Manager"
        )

        st.markdown(
            """
Manage datasets used for training YOLO models.
"""
        )

        st.divider()

        # ======================================================
        # Statistics
        # ======================================================

        try:

            stats = dataset_service.get_statistics()

        except Exception:

            stats = {
                "datasets": 0,
                "images": 0,
                "annotations": 0,
                "versions": 0,
            }

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            metrics.metric(
                "Datasets",
                stats["datasets"],
            )

        with c2:
            metrics.metric(
                "Images",
                stats["images"],
            )

        with c3:
            metrics.metric(
                "Annotations",
                stats["annotations"],
            )

        with c4:
            metrics.metric(
                "Versions",
                stats["versions"],
            )

        st.divider()

        # ======================================================
        # Create Dataset
        # ======================================================

        st.subheader("Create Dataset")

        with st.form("create_dataset"):

            dataset_name = st.text_input(
                "Dataset Name"
            )

            description = st.text_area(
                "Description"
            )

            submitted = st.form_submit_button(
                "Create Dataset",
                use_container_width=True,
            )

        if submitted:

            if dataset_name.strip() == "":

                notifications.warning(
                    "Dataset name is required."
                )

            else:

                try:

                    dataset_service.create(
                        name=dataset_name,
                        description=description,
                    )

                    notifications.success(
                        "Dataset created successfully."
                    )

                    st.rerun()

                except Exception as ex:

                    notifications.error(str(ex))

        st.divider()

        # ======================================================
        # Existing datasets
        # ======================================================

        datasets = dataset_service.get_all()

        if len(datasets) == 0:

            notifications.info(
                "No datasets available."
            )

            footer.render()
            return

        dataset_map = {
            d["name"]: d
            for d in datasets
        }

        dataset_name = st.selectbox(
            "Select Dataset",
            options=list(dataset_map.keys()),
        )

        dataset = dataset_map[dataset_name]

        st.divider()

        # ======================================================
        # Upload Images
        # ======================================================

        st.subheader("Import Images")

        uploaded_files = uploader.upload_images(
            label="Select Images",
            multiple=True,
            key="dataset_images",
        )

        if uploaded_files:

            uploader.preview(uploaded_files)

            if st.button(
                "Import Images",
                use_container_width=True,
            ):

                try:

                    imported = dataset_service.import_images(
                        dataset_id=dataset["id"],
                        uploaded_files=uploaded_files,
                    )

                    notifications.success(
                        f"{imported} images imported successfully."
                    )

                    st.rerun()

                except Exception as ex:

                    notifications.error(str(ex))

        st.divider()

        # ======================================================
        # Dataset Details
        # ======================================================

        st.subheader("Dataset Information")

        info = pd.DataFrame(
            [
                {
                    "Dataset": dataset["name"],
                    "Version": dataset.get(
                        "version",
                        "1.0.0",
                    ),
                    "Status": dataset.get(
                        "status",
                        "Active",
                    ),
                    "Images": dataset.get(
                        "image_count",
                        dataset.get(
                            "image_count",
                            0,
                        ),
                    ),
                    "Annotations": dataset.get(
                        "annotation_count",
                        dataset.get(
                            "annotation_count",
                            0,
                        ),
                    ),
                }
            ]
        )

        st.dataframe(
            info,
            use_container_width=True,
            hide_index=True,
        )

        st.divider()

        # ======================================================
        # Dataset Images
        # ======================================================

        st.subheader("Dataset Images")

        try:

            images = dataset_service.get_images(
                dataset["id"]
            )

        except Exception:

            images = []

        if images:

            df = pd.DataFrame(images)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True,
            )

        else:

            st.info(
                "No images imported yet."
            )

        st.divider()

        # ======================================================
        # Delete Dataset
        # ======================================================

        if st.button(
            "Delete Dataset",
            type="secondary",
            use_container_width=True,
        ):

            try:

                dataset_service.delete(
                    dataset["id"]
                )

                notifications.success(
                    "Dataset deleted."
                )

                st.rerun()

            except Exception as ex:

                notifications.error(
                    str(ex)
                )

        footer.render()


dataset_manager = DatasetManager()


def show_dataset_manager():

    dataset_manager.render()