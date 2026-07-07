"""
=========================================================
LabVisionAI
Charts Component

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Reusable dashboard charts.
=========================================================
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


class Charts:
    """Reusable chart components."""

    @staticmethod
    def line_chart(
        data: pd.DataFrame,
        x: str,
        y: str,
        title: str = "",
    ) -> None:
        """Display a line chart."""

        fig = px.line(
            data,
            x=x,
            y=y,
            title=title,
        )

        fig.update_layout(
            height=350,
            margin=dict(l=20, r=20, t=50, b=20),
            template="plotly_white",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    @staticmethod
    def bar_chart(
        data: pd.DataFrame,
        x: str,
        y: str,
        title: str = "",
    ) -> None:
        """Display a bar chart."""

        fig = px.bar(
            data,
            x=x,
            y=y,
            title=title,
        )

        fig.update_layout(
            height=350,
            margin=dict(l=20, r=20, t=50, b=20),
            template="plotly_white",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    @staticmethod
    def pie_chart(
        data: pd.DataFrame,
        names: str,
        values: str,
        title: str = "",
    ) -> None:
        """Display a pie chart."""

        fig = px.pie(
            data,
            names=names,
            values=values,
            title=title,
            hole=0.35,
        )

        fig.update_layout(
            height=350,
            margin=dict(l=20, r=20, t=50, b=20),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    @staticmethod
    def area_chart(
        data: pd.DataFrame,
        x: str,
        y: str,
        title: str = "",
    ) -> None:
        """Display an area chart."""

        fig = px.area(
            data,
            x=x,
            y=y,
            title=title,
        )

        fig.update_layout(
            height=350,
            margin=dict(l=20, r=20, t=50, b=20),
            template="plotly_white",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    @staticmethod
    def gauge_chart(
        value: float,
        maximum: float = 100,
        title: str = "",
    ) -> None:
        """Display a gauge chart."""

        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=value,
                title={"text": title},
                gauge={
                    "axis": {"range": [0, maximum]},
                    "bar": {"color": "#2563EB"},
                },
            )
        )

        fig.update_layout(
            height=300,
            margin=dict(l=20, r=20, t=50, b=20),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    @staticmethod
    def empty_chart(
        message: str = "No data available.",
    ) -> None:
        """Display placeholder when chart data is unavailable."""

        st.info(message)


charts = Charts()