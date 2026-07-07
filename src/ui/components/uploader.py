"""
=========================================================
LabVisionAI
Uploader Component

Author  : Aishwarya Kumar Singh
Version : 2.0.0

File Upload Component
=========================================================
"""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from src.utils.constants import (
    SUPPORTED_IMAGE_EXTENSIONS,
    SUPPORTED_DOCUMENT_EXTENSIONS,
)


class Uploader:

    # =====================================================
    # Upload Images
    # =====================================================

    def upload_images(
        self,
        label: str = "Upload Images",
        multiple: bool = True,
        key: str | None = None,
    ):

        return st.file_uploader(
            label=label,
            type=[
                "jpg",
                "jpeg",
                "png",
                "bmp",
                "tif",
                "tiff",
            ],
            accept_multiple_files=multiple,
            key=key,
        )

    # =====================================================
    # Upload Reports
    # =====================================================

    def upload_reports(
        self,
        label: str = "Upload Reports",
        key: str | None = None,
    ):

        return st.file_uploader(
            label=label,
            type=[
                "jpg",
                "jpeg",
                "png",
                "bmp",
                "tif",
                "tiff",
                "pdf",
            ],
            accept_multiple_files=True,
            key=key,
        )

    # =====================================================
    # Validation
    # =====================================================

    def validate(
        self,
        uploaded_files,
    ) -> bool:

        if not uploaded_files:

            st.warning(
                "Please upload at least one file."
            )

            return False

        allowed = set()

        for ext in SUPPORTED_IMAGE_EXTENSIONS:

            allowed.add(
                ext.lower()
            )

        for ext in SUPPORTED_DOCUMENT_EXTENSIONS:

            allowed.add(
                ext.lower()
            )

        for uploaded_file in uploaded_files:

            extension = (
                Path(uploaded_file.name)
                .suffix
                .lower()
            )

            if extension not in allowed:

                st.error(
                    f"Unsupported file: {uploaded_file.name}"
                )

                return False

        return True

    # =====================================================
    # Preview
    # =====================================================

    def preview(
        self,
        uploaded_files,
    ):

        if not uploaded_files:

            return

        st.subheader("Preview")

        cols = st.columns(4)

        for index, uploaded_file in enumerate(uploaded_files):

            extension = (
                Path(uploaded_file.name)
                .suffix
                .lower()
            )

            with cols[index % 4]:

                if extension == ".pdf":

                    st.info(uploaded_file.name)

                else:

                    st.image(
                        uploaded_file,
                        caption=uploaded_file.name,
                        use_container_width=True,
                    )

    # =====================================================
    # Count
    # =====================================================

    def file_count(
        self,
        uploaded_files,
    ) -> int:

        if not uploaded_files:

            return 0

        return len(uploaded_files)

    # =====================================================
    # Total Size
    # =====================================================

    def total_size(
        self,
        uploaded_files,
    ) -> int:

        if not uploaded_files:

            return 0

        return sum(
            file.size
            for file in uploaded_files
        )


uploader = Uploader()