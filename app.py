"""
=========================================================
LabVisionAI

Main Application

Author  : Aishwarya Kumar Singh
Version : 1.0.0
=========================================================
"""

from __future__ import annotations

import sys
import streamlit as st
st.write(sys.executable)

from config import (
    APP_NAME,
    APP_VERSION,
)

from src.database.migrations import (
    initialize_database,
)

from src.ui.theme_manager import (
    apply_theme,
)

from src.ui.navigation import (
    render_navigation,
)

from src.ui.app_shell import (
    initialize_session,
)

# --------------------------------------------------------
# Pages
# --------------------------------------------------------

from src.app.dashboard import show_dashboard
from src.app.upload_process import show_upload_process
from src.app.dataset_manager import show_dataset_manager
# from src.app.annotation import show_annotation
from src.app.annotation_tool import show_annotation_tool
from src.app.model_training import show_model_training
from src.app.model_registry import show_model_registry
from src.app.deployment import show_deployment
from src.app.reports import show_reports
from src.app.settings import show_settings


# =========================================================
# Configuration
# =========================================================

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# Initialization
# =========================================================

initialize_database()

initialize_session()
apply_theme()

# =========================================================
# Header
# =========================================================

st.title(APP_NAME)

st.caption(
    f"Version {APP_VERSION}"
)

# =========================================================
# Navigation
# =========================================================

selected_page = render_navigation()

# =========================================================
# Routing
# =========================================================

PAGES = {
    "Dashboard": show_dashboard,
    "Upload & Process": show_upload_process,
    "Dataset Manager": show_dataset_manager,
    "Annotation Tool": show_annotation_tool,
    "Model Training": show_model_training,
    "Model Registry": show_model_registry,
    "Deployment": show_deployment,
    "Reports": show_reports,
    "Settings": show_settings,
}

page = PAGES.get(selected_page)

if page is not None:

    page()

else:

    st.error(
        "Selected page is not available."
    )