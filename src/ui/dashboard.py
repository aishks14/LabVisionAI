"""
=========================================================
LabVisionAI
Dashboard Layout

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Professional dashboard layout utilities.
=========================================================
"""

from __future__ import annotations

import streamlit as st


class DashboardLayout:
    """Reusable dashboard layouts."""

    @staticmethod
    def page_header(
        title: str,
        subtitle: str = "",
    ) -> None:
        """
        Render dashboard header.
        """

        left, right = st.columns([5, 1])

        with left:

            st.markdown(
                f"""
<div class="page-title">
{title}
</div>
""",
                unsafe_allow_html=True,
            )

            if subtitle:
                st.markdown(
                    f"""
<div class="page-subtitle">
{subtitle}
</div>
""",
                    unsafe_allow_html=True,
                )

        with right:

            st.empty()

        st.divider()

    @staticmethod
    def kpi_row():

        return st.columns(4)

    @staticmethod
    def two_column_layout():

        return st.columns([2, 1])

    @staticmethod
    def equal_columns(
        count: int,
    ):

        return st.columns(count)

    @staticmethod
    def wide_left_layout():

        return st.columns([3, 2])

    @staticmethod
    def three_panel_layout():

        return st.columns([2, 2, 1])

    @staticmethod
    def section(
        title: str,
    ):

        st.markdown(f"### {title}")

    @staticmethod
    def spacer(
        height: int = 20,
    ):

        st.markdown(
            f"""
<div style="height:{height}px;"></div>
""",
            unsafe_allow_html=True,
        )

    @staticmethod
    def horizontal_rule():

        st.divider()

    @staticmethod
    def empty_dashboard():

        st.info(
            """
No data available yet.

Upload a pathology report to begin processing.
"""
        )


dashboard_layout = DashboardLayout()