"""
=========================================================
LabVisionAI
Annotation Tool

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Create and manage image annotations.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from src.services.annotation_service import annotation_service
from src.ui.components.cards import cards
from src.ui.components.footer import footer
from src.ui.components.navbar import navbar
from src.ui.components.notifications import notifications


class Annotation:
    """Annotation page."""

    @staticmethod
    def render() -> None:

        navbar.render(
            page_title="Annotation Tool"
        )

        st.markdown(
            """
Create and manage annotations for pathology reports.

Select an image from the annotation dataset to begin.
"""
        )

        st.divider()

        # -------------------------------------------------
        # Statistics
        # -------------------------------------------------

        try:

            statistics = annotation_service.get_statistics()

        except Exception:

            statistics = {
                "images": 0,
                "annotations": 0,
                "completed": 0,
                "pending": 0,
            }

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            cards.metric_card(
                title="Images",
                value=statistics["images"],
                icon="🖼️",
            )

        with col2:

            cards.metric_card(
                title="Annotations",
                value=statistics["annotations"],
                icon="📦",
            )

        with col3:

            cards.metric_card(
                title="Completed",
                value=statistics["completed"],
                icon="✅",
            )

        with col4:

            cards.metric_card(
                title="Pending",
                value=statistics["pending"],
                icon="⏳",
            )

        st.divider()

        # -------------------------------------------------
        # Image Selection
        # -------------------------------------------------

        try:

            image_list = annotation_service.get_images()

        except Exception:

            image_list = []

        if not image_list:

            notifications.info(
                "No images available for annotation."
            )

            footer.render()

            return

        selected_image = st.selectbox(
            "Select Image",
            image_list,
        )

        st.divider()

        left, right = st.columns([3, 2])

        # -------------------------------------------------
        # Image Preview
        # -------------------------------------------------

        with left:

            st.subheader("Image Preview")

            image_path = annotation_service.get_image_path(
                selected_image
            )

            if Path(image_path).exists():

                st.image(
                    image_path,
                    use_container_width=True,
                )

            else:

                notifications.warning(
                    "Image not found."
                )

        # -------------------------------------------------
        # Annotation Panel
        # -------------------------------------------------

        with right:

            st.subheader("Annotation")

            labels = annotation_service.get_labels()

            selected_label = st.selectbox(
                "Label",
                labels,
            )

            confidence = st.slider(
                "Confidence",
                min_value=0.0,
                max_value=1.0,
                value=1.0,
                step=0.01,
            )

            notes = st.text_area(
                "Notes",
                height=120,
            )

            st.divider()

            col1, col2 = st.columns(2)

            with col1:

                save_clicked = st.button(
                    "💾 Save",
                    use_container_width=True,
                )

            with col2:

                clear_clicked = st.button(
                    "🗑 Clear",
                    use_container_width=True,
                )

            if save_clicked:

                try:

                    annotation_service.save_annotation(
                        image_name=selected_image,
                        label=selected_label,
                        confidence=confidence,
                        notes=notes,
                    )

                    notifications.success(
                        "Annotation saved successfully."
                    )

                except Exception as ex:

                    notifications.error(str(ex))

            if clear_clicked:

                notifications.info(
                    "Annotation cleared."
                )

        st.divider()

        st.info(
            """
Bounding box drawing will be enabled after integrating
the annotation canvas component.
"""
        )

        footer.render()


annotation = Annotation()

def show_annotation():
    annotation.render()