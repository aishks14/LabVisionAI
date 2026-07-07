"""
=========================================================
LabVisionAI
Navigation Bar

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Top navigation bar component.
=========================================================
"""

from __future__ import annotations

from datetime import datetime

import streamlit as st

from config import APP_NAME, APP_VERSION


class Navbar:
    """Top navigation bar."""

    @staticmethod
    def render(
        page_title: str,
        username: str = "Administrator",
    ) -> None:
        """
        Render the application navigation bar.
        """

        col_logo, col_title, col_info = st.columns(
            [1.2, 5, 2]
        )

        with col_logo:

            st.markdown(
                f"""
<div style="
font-size:28px;
font-weight:700;
color:#2563EB;
padding-top:6px;">
🧬 {APP_NAME}
</div>
""",
                unsafe_allow_html=True,
            )

        with col_title:

            st.markdown(
                f"""
<div class="page-title">
{page_title}
</div>
""",
                unsafe_allow_html=True,
            )

        with col_info:

            st.markdown(
                f"""
<div style="
text-align:right;
font-size:13px;
color:#6B7280;">

<b>User</b><br>
{username}

<br><br>

<b>Date</b><br>
{datetime.now().strftime("%d %b %Y")}

</div>
""",
                unsafe_allow_html=True,
            )

        st.markdown(
            "<hr style='margin-top:8px;margin-bottom:18px;'>",
            unsafe_allow_html=True,
        )

    @staticmethod
    def application_info():

        st.caption(
            f"{APP_NAME}  •  Version {APP_VERSION}"
        )

    @staticmethod
    def logout_button():

        return st.button(
            "🚪 Logout",
            use_container_width=True,
        )


navbar = Navbar()