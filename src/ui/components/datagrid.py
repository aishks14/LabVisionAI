"""
=========================================================
LabVisionAI
DataGrid Component

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Professional Data Grid Component
=========================================================
"""

from __future__ import annotations

from io import BytesIO

import pandas as pd
import streamlit as st


class DataGrid:
    """Reusable dataframe component."""

    # =====================================================
    # Show DataFrame
    # =====================================================

    def show(
        self,
        dataframe,
        title=None,
        height=300,
        use_container_width=True,
    ):
        if title:
            st.subheader(title)

        st.dataframe(
            dataframe,
            height=height,
            use_container_width=use_container_width,
        )

        if dataframe is None or dataframe.empty:

            st.info("No data available.")

            return

        st.dataframe(
            dataframe,
            use_container_width=True,
            hide_index=True,
            height=height,
        )

    # =====================================================
    # Editable Grid
    # =====================================================

    def editor(
        self,
        dataframe: pd.DataFrame,
        title: str | None = None,
        key: str = "editor",
        height: int = 400,
    ) -> pd.DataFrame:

        if title:

            st.subheader(title)

        if dataframe is None:

            dataframe = pd.DataFrame()

        edited = st.data_editor(
            dataframe,
            use_container_width=True,
            hide_index=True,
            key=key,
            height=height,
            num_rows="dynamic",
        )

        return edited

    # =====================================================
    # CSV Download
    # =====================================================

    def download_csv(
        self,
        dataframe: pd.DataFrame,
        filename: str = "data.csv",
        label: str = "Download CSV",
    ):

        if dataframe is None or dataframe.empty:

            return

        csv = dataframe.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label=label,
            data=csv,
            file_name=filename,
            mime="text/csv",
            use_container_width=True,
        )

    # =====================================================
    # Excel Download
    # =====================================================

    def download_excel(
        self,
        dataframe: pd.DataFrame,
        filename: str = "data.xlsx",
        label: str = "Download Excel",
    ):

        if dataframe is None or dataframe.empty:

            return

        output = BytesIO()

        with pd.ExcelWriter(
            output,
            engine="openpyxl",
        ) as writer:

            dataframe.to_excel(
                writer,
                index=False,
                sheet_name="Sheet1",
            )

        st.download_button(
            label=label,
            data=output.getvalue(),
            file_name=filename,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

    # =====================================================
    # JSON Download
    # =====================================================

    def download_json(
        self,
        dataframe: pd.DataFrame,
        filename: str = "data.json",
        label: str = "Download JSON",
    ):

        if dataframe is None or dataframe.empty:

            return

        json_data = dataframe.to_json(
            orient="records",
            indent=4,
        )

        st.download_button(
            label=label,
            data=json_data,
            file_name=filename,
            mime="application/json",
            use_container_width=True,
        )

    # =====================================================
    # Metrics Table
    # =====================================================

    def metrics_table(
        self,
        metrics: dict,
    ):

        if not metrics:

            st.info("No metrics available.")

            return

        df = pd.DataFrame(
            list(metrics.items()),
            columns=[
                "Metric",
                "Value",
            ],
        )

        self.show(df, height=250)

    # =====================================================
    # Searchable Table
    # =====================================================

    def searchable(
        self,
        dataframe: pd.DataFrame,
        key: str = "search",
    ):

        if dataframe is None or dataframe.empty:

            st.info("No records found.")

            return

        search = st.text_input(
            "Search",
            key=key,
        )

        if search:

            mask = dataframe.astype(str).apply(
                lambda col: col.str.contains(
                    search,
                    case=False,
                    na=False,
                )
            ).any(axis=1)

            dataframe = dataframe.loc[mask]

        self.show(dataframe)


datagrid = DataGrid()