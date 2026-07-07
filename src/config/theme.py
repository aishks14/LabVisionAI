"""
=========================================================
LabVisionAI
Application Theme

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Central Design System

All UI components should use values from this module.

=========================================================
"""

from dataclasses import dataclass


# =========================================================
# Color Palette
# =========================================================

@dataclass(frozen=True)
class Colors:

    # Primary Brand
    PRIMARY = "#2563EB"
    PRIMARY_DARK = "#1D4ED8"
    PRIMARY_LIGHT = "#60A5FA"

    # Secondary
    SECONDARY = "#14B8A6"

    # Accent
    ACCENT = "#F59E0B"

    # Success
    SUCCESS = "#16A34A"

    # Warning
    WARNING = "#F59E0B"

    # Error
    ERROR = "#DC2626"

    # Information
    INFO = "#0284C7"

    # Background
    BACKGROUND = "#F8FAFC"

    # Surface
    SURFACE = "#FFFFFF"

    # Sidebar
    SIDEBAR = "#0F172A"

    # Navbar
    NAVBAR = "#FFFFFF"

    # Border
    BORDER = "#E5E7EB"

    # Text
    TEXT = "#111827"
    TEXT_SECONDARY = "#6B7280"

    # Table
    TABLE_HEADER = "#F1F5F9"

    # Hover
    HOVER = "#EEF2FF"


# =========================================================
# Typography
# =========================================================

@dataclass(frozen=True)
class Typography:

    FONT_FAMILY = "Inter"
    TITLE_SIZE = "32px"
    SUBTITLE_SIZE = "22px"
    HEADING_SIZE = "18px"
    BODY_SIZE = "14px"
    SMALL_SIZE = "12px"
    FONT_WEIGHT_NORMAL = 400
    FONT_WEIGHT_MEDIUM = 500
    FONT_WEIGHT_BOLD = 700


# =========================================================
# Layout
# =========================================================

@dataclass(frozen=True)
class Layout:

    PAGE_PADDING = "1.5rem"
    CARD_PADDING = "1rem"
    BORDER_RADIUS = "16px"
    GAP = "1rem"
    SIDEBAR_WIDTH = "280px"
    MAX_CONTENT_WIDTH = "100%"


# =========================================================
# Shadows
# =========================================================

@dataclass(frozen=True)
class Shadows:

    SMALL = "0 1px 3px rgba(0,0,0,0.08)"
    MEDIUM = "0 4px 10px rgba(0,0,0,0.10)"
    LARGE = "0 10px 25px rgba(0,0,0,0.15)"


# =========================================================
# Buttons
# =========================================================

@dataclass(frozen=True)
class Buttons:

    HEIGHT = "42px"
    BORDER_RADIUS = "10px"
    FONT_SIZE = "14px"


# =========================================================
# Cards
# =========================================================

@dataclass(frozen=True)
class Cards:

    BORDER_RADIUS = "18px"
    PADDING = "20px"
    SHADOW = "0 6px 18px rgba(0,0,0,0.08)"


# =========================================================
# Tables
# =========================================================

@dataclass(frozen=True)
class Tables:

    ROW_HEIGHT = 42
    HEADER_HEIGHT = 48
    BORDER_RADIUS = 10


# =========================================================
# Charts
# =========================================================

@dataclass(frozen=True)
class Charts:

    HEIGHT = 350
    BORDER_RADIUS = 12


# =========================================================
# Animation
# =========================================================

@dataclass(frozen=True)
class Animation:

    FAST = "0.15s"
    NORMAL = "0.30s"
    SLOW = "0.50s"


# =========================================================
# Icons
# =========================================================

@dataclass(frozen=True)
class Icons:

    SMALL = "16px"
    MEDIUM = "20px"
    LARGE = "28px"
    EXTRA_LARGE = "36px"


# =========================================================
# Dashboard
# =========================================================

@dataclass(frozen=True)
class Dashboard:

    KPI_CARD_HEIGHT = 130
    CHART_HEIGHT = 350
    TABLE_HEIGHT = 450


# =========================================================
# Theme Singleton
# =========================================================

COLORS = Colors()
TYPOGRAPHY = Typography()
LAYOUT = Layout()
SHADOWS = Shadows()
BUTTONS = Buttons()
CARDS = Cards()
TABLES = Tables()
CHARTS = Charts()
ANIMATION = Animation()
ICONS = Icons()
DASHBOARD = Dashboard()