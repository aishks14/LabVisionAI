"""
=========================================================
LabVisionAI
Annotation Tool

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Professional Annotation Tool
=========================================================
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st
from PIL import Image

from src.services.annotation_service import (
    annotation_service,
)
from src.services.dataset_service import (
    dataset_service,
)
from src.ui.components.footer import footer
from src.ui.components.navbar import navbar
from src.ui.components.notifications import (
    notifications,
)


class AnnotationTool:

    LABELS = [

        "Patient_Name",
        "Patient_ID",
        "Age",
        "Gender",
        "Doctor",
        "Hospital",
        "Collection_Date",
        "Report_Date",
        "Test_Name",
        "Result",
        "Unit",
        "Reference_Range",

    ]

    @staticmethod
    def render():

        navbar.render(
            page_title="Annotation Tool"
        )

        st.markdown(
            """
Create bounding-box annotations for training the
YOLO detection model.
"""
        )

        st.divider()

        # ===================================================
        # DATASET SELECTION
        # ===================================================

        datasets = dataset_service.get_all()

        if len(datasets) == 0:

            notifications.warning(
                "Please create a dataset first."
            )

            footer.render()

            return

        dataset_map = {

            d["name"]: d

            for d in datasets

        }

        dataset_name = st.selectbox(
            "Dataset",
            list(dataset_map.keys()),
        )

        dataset = dataset_map[
            dataset_name
        ]

        images = annotation_service.get_dataset_images(
            dataset["id"]
        )

        if len(images) == 0:

            notifications.warning(
                "No images available."
            )

            footer.render()

            return

        # ===================================================
        # IMAGE NAVIGATION
        # ===================================================

        image_names = [
            image["filename"]
            for image in images
        ]

        # Initialize session state
        if "annotation_index" not in st.session_state:
            st.session_state["annotation_index"] = 0

        # Keep index within bounds
        st.session_state["annotation_index"] = min(
            max(st.session_state["annotation_index"], 0),
            len(image_names) - 1,
        )

        selected_image = st.selectbox(
            "Image",
            image_names,
            index=st.session_state["annotation_index"],
        )

        current_image = None

        for image in images:
            if image["filename"] == selected_image:
                current_image = image
                break
        
        st.session_state["annotation_index"] = image_names.index(
            selected_image
        )

        st.divider()

        # ===================================================
        # LAYOUT
        # ===================================================

        left, right = st.columns(
            [3, 2]
        )

        # ===================================================
        # IMAGE PANEL
        # ===================================================

        with left:

            st.subheader(
                "Image"
            )

            image_path = Path(
                current_image[
                    "image_path"
                ]
            )

            pil_image = Image.open(
                image_path
            )

            st.image(
                pil_image,
                use_container_width=True,
            )

        # ===================================================
        # CONTROL PANEL
        # ===================================================

        with right:

            st.subheader(
                "Annotation"
            )

            label = st.selectbox(
                "Label",
                self.LABELS
                if False else AnnotationTool.LABELS,
            )

            st.caption(
                "Bounding Box (Normalized)"
            )

            x = st.number_input(
                "Center X",
                0.0,
                1.0,
                0.50,
                0.001,
            )

            y = st.number_input(
                "Center Y",
                0.0,
                1.0,
                0.50,
                0.001,
            )

            w = st.number_input(
                "Width",
                0.0,
                1.0,
                0.20,
                0.001,
            )

            h = st.number_input(
                "Height",
                0.0,
                1.0,
                0.05,
                0.001,
            )

            confidence = st.slider(
                "Confidence",
                0.0,
                1.0,
                1.0,
            )

            notes = st.text_area(
                "Notes"
            )

        st.divider()
        
        # ===================================================
        # EXISTING ANNOTATIONS
        # ===================================================

        annotations = annotation_service.get_annotations(
            current_image["filename"]
        )

        st.subheader("Current Annotations")

        if annotations:

            annotation_df = pd.DataFrame(
                annotations
            )

            st.dataframe(
                annotation_df,
                use_container_width=True,
                hide_index=True,
                height=220,
            )

        else:

            st.info(
                "No annotations available for this image."
            )

        st.divider()

        # ===================================================
        # SAVE ANNOTATION
        # ===================================================

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "💾 Save Annotation",
                use_container_width=True,
            ):

                try:

                    annotation_service.add_annotation(
                        dataset_id=dataset["id"],
                        image_name=current_image["filename"],
                        label=label,
                        bbox_x=x,
                        bbox_y=y,
                        bbox_width=w,
                        bbox_height=h,
                        confidence=confidence,
                        notes=notes,
                    )

                    annotation_service.export_yolo_labels(
                        current_image["filename"]
                    )

                    notifications.success(
                        "Annotation saved successfully."
                    )

                    st.rerun()

                except Exception as ex:

                    notifications.error(
                        str(ex)
                    )

        with col2:

            if st.button(
                "📄 Export YOLO",
                use_container_width=True,
            ):

                try:

                    output = (
                        annotation_service.export_yolo_labels(
                            current_image["id"]
                        )
                    )

                    notifications.success(
                        f"YOLO label created:\n{output}"
                    )

                except Exception as ex:

                    notifications.error(
                        str(ex)
                    )

        st.divider()

        # ===================================================
        # DELETE ANNOTATION
        # ===================================================

        if annotations:

            ids = {

                f'{a["id"]} | {a["label"]}':
                a["id"]

                for a in annotations

            }

            selected = st.selectbox(
                "Delete Annotation",
                list(ids.keys()),
            )

            if st.button(
                "🗑 Delete Selected",
                use_container_width=True,
            ):

                try:

                    annotation_service.delete_annotation(
                        ids[selected]
                    )

                    annotation_service.export_yolo_labels(
                        current_image["id"]
                    )

                    notifications.success(
                        "Annotation deleted."
                    )

                    st.rerun()

                except Exception as ex:

                    notifications.error(
                        str(ex)
                    )

        st.divider()

        # ===================================================
        # DATASET VALIDATION
        # ===================================================

        validation = (
            annotation_service.validate_dataset(
                dataset["id"]
            )
        )

        if validation["valid"]:

            st.success(
                "Dataset is ready for training."
            )

        else:

            st.warning(
                f'{len(validation["missing_annotations"])} image(s) still need annotations.'
            )

            with st.expander(
                "Images Without Annotations"
            ):

                for image in validation[
                    "missing_annotations"
                ]:

                    st.write(
                        "•",
                        image,
                    )

        st.divider()

        # ===================================================
        # IMAGE NAVIGATION
        # ===================================================

        current_index = image_names.index(
            current_image["filename"]
        )

        c1, c2, c3 = st.columns(3)

        with c1:

            if st.button(
                "⬅ Previous",
                use_container_width=True,
                disabled=current_index == 0,
            ):

                st.session_state[
                    "annotation_index"
                ] = current_index - 1

                st.rerun()

        with c2:

            st.markdown(
                f"""
                <div style="text-align:center;
                font-size:18px;
                font-weight:bold;">
                {current_index+1} / {len(image_names)}
                </div>
                """,
                unsafe_allow_html=True,
            )

        with c3:

            if st.button(
                "Next ➡",
                use_container_width=True,
                disabled=current_index == len(image_names)-1,
            ):

                st.session_state[
                    "annotation_index"
                ] = current_index + 1

                st.rerun()

        footer.render()

annotation_tool = AnnotationTool()

def show_annotation_tool():
    annotation_tool.render()