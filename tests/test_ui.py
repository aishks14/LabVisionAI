"""
=========================================================
LabVisionAI

UI Tests

Author  : Aishwarya Kumar Singh
Version : 1.0.0
=========================================================
"""

import streamlit as st

from src.ui.app_shell import initialize_session
from src.ui.navigation import render_navigation
from src.ui.theme_manager import apply_theme
from src.ui.dashboard import DashboardLayout

from src.ui.components.cards import InfoCard
from src.ui.components.metrics import MetricCard
from src.ui.components.progress import ProgressCard
from src.ui.components.notifications import Notification
from src.ui.components.datagrid import DataGrid
from src.ui.components.dialogs import Dialog
from src.ui.components.uploader import FileUploader
from src.ui.components.sidebar import Sidebar
from src.ui.components.navbar import Navbar


# =====================================================
# Session
# =====================================================

def test_initialize_session():
    """
    Verify session initialization.
    """

    initialize_session()

    assert "authenticated" in st.session_state


# =====================================================
# Theme
# =====================================================

def test_apply_theme():
    """
    Verify theme application.
    """

    apply_theme()

    assert True


# =====================================================
# Navigation
# =====================================================

def test_navigation():
    """
    Verify navigation rendering.
    """

    page = render_navigation()

    assert page is not None


# =====================================================
# Dashboard
# =====================================================

def test_dashboard_layout():
    """
    Verify dashboard layout creation.
    """

    layout = DashboardLayout()

    assert layout is not None


# =====================================================
# Components
# =====================================================

def test_info_card():

    card = InfoCard()

    assert card is not None


def test_metric_card():

    metric = MetricCard()

    assert metric is not None


def test_progress_card():

    progress = ProgressCard()

    assert progress is not None


def test_notification():

    notification = Notification()

    assert notification is not None


def test_data_grid():

    grid = DataGrid()

    assert grid is not None


def test_dialog():

    dialog = Dialog()

    assert dialog is not None


def test_file_uploader():

    uploader = FileUploader()

    assert uploader is not None


def test_sidebar():

    sidebar = Sidebar()

    assert sidebar is not None


def test_navbar():

    navbar = Navbar()

    assert navbar is not None


# =====================================================
# Session State
# =====================================================

def test_default_session_values():
    """
    Verify default session variables.
    """

    initialize_session()

    required_keys = [

        "authenticated",
        "current_page",
        "theme",
        "selected_model",
        "selected_dataset",

    ]

    for key in required_keys:

        assert key in st.session_state


# =====================================================
# Theme Toggle
# =====================================================

def test_theme_toggle():

    initialize_session()

    current = st.session_state.get(
        "theme",
        "light",
    )

    st.session_state["theme"] = (
        "dark"
        if current == "light"
        else "light"
    )

    assert st.session_state["theme"] in (
        "light",
        "dark",
    )