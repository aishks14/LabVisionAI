"""
=========================================================
LabVisionAI
Theme Manager

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Professional UI theme manager.
=========================================================
"""

from __future__ import annotations

import streamlit as st


class ThemeManager:
    """Application theme manager."""

    @staticmethod
    def apply() -> None:
        """Apply the LabVisionAI theme."""

        st.markdown(
            """
<style>

/* =====================================================
   Global
===================================================== */

:root{
    --primary:#2563eb;
    --primary-dark:#1d4ed8;
    --success:#16a34a;
    --warning:#f59e0b;
    --danger:#dc2626;

    --background:#f5f7fb;
    --surface:#ffffff;

    --text:#111827;
    --muted:#6b7280;

    --border:#e5e7eb;

    --radius:14px;
}

/* =====================================================
   Main App
===================================================== */

.stApp{
    background:var(--background);
}

/* =====================================================
   Sidebar
===================================================== */

section[data-testid="stSidebar"]{
    background:#0f172a;
}

section[data-testid="stSidebar"] *{
    color:white;
}

/* =====================================================
   Headers
===================================================== */

.page-title{
    font-size:34px;
    font-weight:700;
    color:var(--text);
}

.page-subtitle{
    color:var(--muted);
    font-size:15px;
}

/* =====================================================
   Cards
===================================================== */

.lv-card{

    background:var(--surface);

    border-radius:var(--radius);

    border:1px solid var(--border);

    padding:22px;

    box-shadow:
        0 2px 10px rgba(0,0,0,.05);

    margin-bottom:18px;
}

.lv-card-title{

    font-size:15px;

    color:var(--muted);

    margin-bottom:8px;
}

.lv-card-value{

    font-size:34px;

    font-weight:700;

    color:var(--text);
}

/* =====================================================
   Buttons
===================================================== */

.stButton>button{

    width:100%;

    border-radius:10px;

    border:none;

    padding:12px;

    font-weight:600;

    background:var(--primary);

    color:white;

    transition:.25s;
}

.stButton>button:hover{

    background:var(--primary-dark);

    color:white;
}

/* =====================================================
   DataFrames
===================================================== */

[data-testid="stDataFrame"]{

    border-radius:12px;

    overflow:hidden;

    border:1px solid var(--border);
}

/* =====================================================
   Inputs
===================================================== */

.stTextInput input,
.stNumberInput input,
.stSelectbox,
.stDateInput{

    border-radius:10px !important;
}

/* =====================================================
   Metric
===================================================== */


[data-testid="metric-container"]{
    background:white;

    border-radius:14px;

    border:1px solid var(--border);

    padding:18px;

    box-shadow:
        0 2px 8px rgba(0,0,0,.04);
}

/* =====================================================
   Tabs
===================================================== */

button[data-baseweb="tab"]{

    font-weight:600;
}

/* =====================================================
   Footer
===================================================== */

.footer{

    text-align:center;

    color:var(--muted);

    padding:20px;
}

</style>
""",
            unsafe_allow_html=True,
        )


theme_manager = ThemeManager()


def apply_theme() -> None:
    """
    Compatibility helper.
    Allows importing:
        from src.ui.theme_manager import apply_theme
    while internally using ThemeManager.
    """
    theme_manager.apply()

__all__ = [
    "ThemeManager",
    "theme_manager",
    "apply_theme",
]