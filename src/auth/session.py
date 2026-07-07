"""
=========================================================
LabVisionAI
Session Manager

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Application session management.
=========================================================
"""

from __future__ import annotations

from typing import Any

import streamlit as st


class SessionManager:
    """Application session manager."""

    @staticmethod
    def initialize() -> None:
        defaults = {
            "authenticated": False,
            "user_id": None,
            "username": None,
            "role": None,
            "theme": "light",
            "active_page": "Dashboard",
            "last_result": None,
            "selected_dataset": None,
            "selected_model": None,
        }

        for key, value in defaults.items():
            st.session_state.setdefault(key, value)

    @staticmethod
    def login(
        user_id: int,
        username: str,
        role: str,
    ) -> None:
        st.session_state.authenticated = True
        st.session_state.user_id = user_id
        st.session_state.username = username
        st.session_state.role = role

    @staticmethod
    def logout() -> None:
        keys = list(st.session_state.keys())

        for key in keys:
            del st.session_state[key]

        SessionManager.initialize()

    @staticmethod
    def is_authenticated() -> bool:
        return st.session_state.get(
            "authenticated",
            False,
        )

    @staticmethod
    def user_id() -> int | None:
        return st.session_state.get("user_id")

    @staticmethod
    def username() -> str | None:
        return st.session_state.get("username")

    @staticmethod
    def role() -> str | None:
        return st.session_state.get("role")

    @staticmethod
    def set(key: str, value: Any) -> None:
        st.session_state[key] = value

    @staticmethod
    def get(
        key: str,
        default: Any = None,
    ) -> Any:
        return st.session_state.get(
            key,
            default,
        )

    @staticmethod
    def remove(key: str) -> None:
        if key in st.session_state:
            del st.session_state[key]


session = SessionManager()