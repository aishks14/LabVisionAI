"""
=========================================================
LabVisionAI
UI Styles

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Global application styles.
=========================================================
"""

import streamlit as st


def load_styles() -> None:
    """Load global CSS styles."""

    st.markdown(
        """
<style>

/* =====================================================
   Global
===================================================== */

:root{
    --primary:#2563eb;
    --primary-hover:#1d4ed8;

    --success:#16a34a;
    --warning:#f59e0b;
    --danger:#dc2626;

    --background:#f5f7fb;
    --surface:#ffffff;

    --border:#e5e7eb;

    --text:#111827;
    --secondary:#6b7280;

    --radius:14px;
}

/* =====================================================
   Main App
===================================================== */

.stApp{
    background:var(--background);
    color:var(--text);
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
   Header
===================================================== */

.page-title{
    font-size:34px;
    font-weight:700;
    color:var(--text);
}

.page-subtitle{
    font-size:15px;
    color:var(--secondary);
    margin-bottom:15px;
}

/* =====================================================
   Cards
===================================================== */

.lv-card{
    background:var(--surface);
    border:1px solid var(--border);
    border-radius:var(--radius);
    padding:20px;
    margin-bottom:18px;
    box-shadow:0 2px 8px rgba(0,0,0,0.05);
}

.lv-card-title{
    font-size:14px;
    color:var(--secondary);
    margin-bottom:8px;
}

.lv-card-value{
    font-size:30px;
    font-weight:700;
    color:var(--text);
}

.lv-card-footer{
    font-size:13px;
    color:var(--secondary);
    margin-top:10px;
}

/* =====================================================
   Buttons
===================================================== */

.stButton>button{
    width:100%;
    background:var(--primary);
    color:white;
    border:none;
    border-radius:10px;
    padding:12px;
    font-weight:600;
}

.stButton>button:hover{
    background:var(--primary-hover);
    color:white;
}

/* =====================================================
   Inputs
===================================================== */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea{
    border-radius:10px !important;
}

div[data-baseweb="select"]{
    border-radius:10px;
}

/* =====================================================
   Metrics
===================================================== */

[data-testid="metric-container"]{
    background:white;
    border:1px solid var(--border);
    border-radius:14px;
    padding:16px;
    box-shadow:0 2px 8px rgba(0,0,0,.05);
}

/* =====================================================
   Dataframes
===================================================== */

[data-testid="stDataFrame"]{
    border-radius:12px;
    border:1px solid var(--border);
    overflow:hidden;
}

/* =====================================================
   File Uploader
===================================================== */

[data-testid="stFileUploader"]{
    border-radius:12px;
}

/* =====================================================
   Expanders
===================================================== */

.streamlit-expanderHeader{
    font-weight:600;
}

/* =====================================================
   Footer
===================================================== */

.app-footer{
    margin-top:40px;
    padding-top:20px;
    border-top:1px solid var(--border);
    text-align:center;
    color:var(--secondary);
    font-size:13px;
}

/* =====================================================
   Utility Classes
===================================================== */

.text-center{
    text-align:center;
}

.text-right{
    text-align:right;
}

.mt-10{margin-top:10px;}
.mt-20{margin-top:20px;}
.mt-30{margin-top:30px;}

.mb-10{margin-bottom:10px;}
.mb-20{margin-bottom:20px;}
.mb-30{margin-bottom:30px;}

</style>
""",
        unsafe_allow_html=True,
    )