"""
=========================================================
LabVisionAI
Theme

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Application theme configuration.
=========================================================
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Theme:
    """Application theme configuration."""

    name: str
    primary: str
    secondary: str
    success: str
    warning: str
    danger: str
    background: str
    surface: str
    text: str
    border: str


LIGHT_THEME = Theme(
    name="Light",
    primary="#2563EB",
    secondary="#6B7280",
    success="#16A34A",
    warning="#F59E0B",
    danger="#DC2626",
    background="#F5F7FB",
    surface="#FFFFFF",
    text="#111827",
    border="#E5E7EB",
)


DARK_THEME = Theme(
    name="Dark",
    primary="#3B82F6",
    secondary="#9CA3AF",
    success="#22C55E",
    warning="#FBBF24",
    danger="#EF4444",
    background="#0F172A",
    surface="#1E293B",
    text="#F8FAFC",
    border="#334155",
)


class ThemeManager:
    """Manages application themes."""

    _themes = {
        "light": LIGHT_THEME,
        "dark": DARK_THEME,
    }

    _active_theme = "light"

    @classmethod
    def get_theme(cls) -> Theme:
        return cls._themes[cls._active_theme]

    @classmethod
    def set_theme(cls, theme_name: str) -> None:
        theme_name = theme_name.lower()

        if theme_name not in cls._themes:
            raise ValueError(
                f"Unknown theme: {theme_name}"
            )

        cls._active_theme = theme_name

    @classmethod
    def active_theme_name(cls) -> str:
        return cls._active_theme

    @classmethod
    def available_themes(cls) -> list[str]:
        return list(cls._themes.keys())

    @classmethod
    def is_dark(cls) -> bool:
        return cls._active_theme == "dark"

    @classmethod
    def is_light(cls) -> bool:
        return cls._active_theme == "light"