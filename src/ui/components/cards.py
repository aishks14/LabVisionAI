"""
=========================================================
LabVisionAI
Cards Component

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Reusable dashboard cards.
=========================================================
"""

from __future__ import annotations

import streamlit as st


class Cards:
    """Reusable dashboard cards."""

    @staticmethod
    def metric_card(
        title: str,
        value: str | int | float,
        subtitle: str = "",
        icon: str = "📊",
        delta: str | None = None,
    ) -> None:
        """
        Display a KPI metric card.
        """

        with st.container():

            st.markdown(
                f"""
<div class="lv-card">

<div style="display:flex;
justify-content:space-between;
align-items:center;">

<div class="lv-card-title">
{title}
</div>

<div style="font-size:30px;">
{icon}
</div>

</div>

<div class="lv-card-value">
{value}
</div>

<div class="lv-card-footer">
{subtitle}
</div>

</div>
""",
                unsafe_allow_html=True,
            )

            if delta:
                st.caption(delta)

    @staticmethod
    def info_card(
        title: str,
        content: str,
        icon: str = "ℹ️",
    ) -> None:
        """
        Display an information card.
        """

        st.markdown(
            f"""
<div class="lv-card">

<h4>{icon} {title}</h4>

<p>
{content}
</p>

</div>
""",
            unsafe_allow_html=True,
        )

    @staticmethod
    def status_card(
        title: str,
        status: str,
        color: str = "#16A34A",
    ) -> None:
        """
        Display status card.
        """

        st.markdown(
            f"""
<div class="lv-card">

<div class="lv-card-title">
{title}
</div>

<div style="
font-size:22px;
font-weight:bold;
color:{color};">

{status}

</div>

</div>
""",
            unsafe_allow_html=True,
        )

    @staticmethod
    def feature_card(
        title: str,
        description: str,
        icon: str,
        button_text: str,
        key: str,
    ) -> bool:
        """
        Display a feature card with action button.

        Returns
        -------
        bool
            True if button clicked.
        """

        st.markdown(
            f"""
<div class="lv-card">

<div style="font-size:42px;">
{icon}
</div>

<h4>{title}</h4>

<p>
{description}
</p>

</div>
""",
            unsafe_allow_html=True,
        )

        return st.button(
            button_text,
            key=key,
            use_container_width=True,
        )

    @staticmethod
    def summary_card(
        title: str,
        items: dict,
    ) -> None:
        """
        Display summary information.
        """

        st.markdown(
            f"""
<div class="lv-card">

<h4>{title}</h4>

</div>
""",
            unsafe_allow_html=True,
        )

        for key, value in items.items():
            left, right = st.columns([3, 1])

            with left:
                st.write(key)

            with right:
                st.write(value)


cards = Cards()