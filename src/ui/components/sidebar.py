"""
=========================================================
LabVisionAI
Sidebar Component

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Application sidebar navigation.
=========================================================
"""

from __future__ import annotations

import streamlit as st

from config import APP_NAME, APP_VERSION


class Sidebar:
    """Application sidebar."""

    MENU_ITEMS = [
        ("📊", "Dashboard"),
        ("📄", "Upload & Process"),
        ("🗂️", "Dataset Manager"),
        ("✏️", "Annotation"),
        ("🧠", "Model Training"),
        ("📦", "Model Registry"),
        ("🚀", "Deployment"),
        ("📈", "Reports"),
        ("⚙️", "Settings"),
    ]

    @staticmethod
    def render(
        current_page: str = "Dashboard",
        username: str = "Administrator",
    ) -> str:
        """
        Render application sidebar.

        Returns
        -------
        str
            Selected page.
        """

        with st.sidebar:

            st.markdown(
                f"""
                <div style="text-align:center;">
                    <h2 style="color:#2563EB;margin-bottom:0;">
                        🧬 {APP_NAME}
                    </h2>
                    <p style="color:#6B7280;">
                        Version {APP_VERSION}
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.divider()

            pages = [
                item[1]
                for item in Sidebar.MENU_ITEMS
            ]

            labels = [
                f"{icon} {title}"
                for icon, title in Sidebar.MENU_ITEMS
            ]

            default_index = (
                pages.index(current_page)
                if current_page in pages
                else 0
            )

            selected = st.radio(
                "Navigation",
                labels,
                index=default_index,
                label_visibility="collapsed",
            )

            selected_page = selected.split(" ", 1)[1]

            st.divider()

            st.markdown("### 👤 User")

            st.write(username)

            st.caption("Role : Administrator")

            st.divider()

            st.markdown("### 💾 System")

            st.caption("OCR Engine : PaddleOCR")

            st.caption("Detector : YOLO")

            st.caption("Status : 🟢 Ready")

            st.divider()

            st.caption(
                "© 2026 LabVisionAI"
            )

        return selected_page


sidebar = Sidebar()