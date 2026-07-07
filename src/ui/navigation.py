"""
=========================================================
LabVisionAI
Navigation

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Application navigation manager.
=========================================================
"""

from __future__ import annotations

import streamlit as st

from src.auth.authorization import authorization


class Navigation:

    MENU = [
        {
            "title": "Dashboard",
            "icon": "📊",
            "permission": "dashboard",
        },
        {
            "title": "Upload & Process",
            "icon": "📄",
            "permission": "upload",
        },
        {
            "title": "Dataset Manager",
            "icon": "🗂️",
            "permission": "datasets",
        },
        {
            "title": "Annotation Tool",
            "icon": "✏️",
            "permission": "annotations",
        },
        {
            "title": "Model Training",
            "icon": "🧠",
            "permission": "training",
        },
        {
            "title": "Model Registry",
            "icon": "📦",
            "permission": "models",
        },
        {
            "title": "Deployment",
            "icon": "🚀",
            "permission": "deployment",
        },
        {
            "title": "Reports",
            "icon": "📈",
            "permission": "reports",
        },
        {
            "title": "Settings",
            "icon": "⚙️",
            "permission": "settings",
        },
    ]

    @classmethod
    def available_pages(cls):
        # Development mode
        if not st.session_state.get("authenticated", False):
            return cls.MENU.copy()

        pages = []
        for item in cls.MENU:
            if authorization.has_permission(
                item["permission"]
            ):
                pages.append(item)
        return pages

    @classmethod
    def render(cls) -> str:

        pages = cls.available_pages()

        labels = [
            f'{page["icon"]}  {page["title"]}'
            for page in pages
        ]

        index = 0

        if "active_page" in st.session_state:

            current = st.session_state.active_page

            for i, page in enumerate(pages):

                if page["title"] == current:
                    index = i
                    break

        selected = st.radio(
            "",
            labels,
            index=index,
        )

        selected_page = None

        for page in pages:

            label = (
                f'{page["icon"]}  {page["title"]}'
            )

            if label == selected:

                selected_page = page["title"]

                break

        st.session_state.active_page = selected_page

        return selected_page


navigation = Navigation()


def render_navigation():
    return navigation.render()


__all__ = [
    "Navigation",
    "navigation",
    "render_navigation",
]