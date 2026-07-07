"""
=========================================================
LabVisionAI
Footer Component

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Reusable application footer.
=========================================================
"""

from __future__ import annotations

from datetime import datetime

import streamlit as st

from config import (
    APP_NAME,
    APP_VERSION,
    ENVIRONMENT,
)


class Footer:
    """Reusable footer component."""

    @staticmethod
    def render() -> None:
        """
        Render application footer.
        """

        st.divider()

        col1, col2, col3 = st.columns([3, 2, 2])

        with col1:

            st.caption(
                f"© {datetime.now().year} {APP_NAME}. All Rights Reserved."
            )

        with col2:

            st.caption(
                f"Version : {APP_VERSION}"
            )

        with col3:

            st.caption(
                f"Environment : {ENVIRONMENT}"
            )

    @staticmethod
    def compact() -> None:
        """
        Compact footer for dialogs/pages.
        """

        st.markdown(
            f"""
<div class="app-footer">

<b>{APP_NAME}</b><br>

Version {APP_VERSION}

</div>
""",
            unsafe_allow_html=True,
        )


footer = Footer()