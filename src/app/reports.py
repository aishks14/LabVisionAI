"""
=========================================================
LabVisionAI
Reports

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Manage OCR processed reports.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from src.services.report_service import (
    report_service,
)

from src.ui.components.datagrid import (
    datagrid,
)

from src.ui.components.footer import (
    footer,
)

from src.ui.components.metrics import (
    metrics,
)

from src.ui.components.navbar import (
    navbar,
)

from src.ui.components.notifications import (
    notifications,
)

from src.ui.components.progress import (
    progress,
)


class Reports:
    """Reports page."""

    @staticmethod
    def render() -> None:

        navbar.render(
            page_title="Reports"
        )

        st.title(
            "OCR Reports"
        )

        st.markdown(
            """
Browse, search, validate, preview and export
OCR processed reports.
"""
        )

        st.divider()

        # -------------------------------------------------
        # Statistics
        # -------------------------------------------------

        try:

            statistics = (
                report_service.get_statistics()
            )

        except Exception:

            statistics = {
                "total_reports": 0,
                "today_reports": 0,
                "successful_reports": 0,
                "failed_reports": 0,
            }

        metrics.metric_row(
            [
                {
                    "label": "Total Reports",
                    "value": statistics.get(
                        "total_reports",
                        0,
                    ),
                },
                {
                    "label": "Today's Reports",
                    "value": statistics.get(
                        "today_reports",
                        0,
                    ),
                },
                {
                    "label": "Successful",
                    "value": statistics.get(
                        "successful_reports",
                        0,
                    ),
                },
                {
                    "label": "Failed",
                    "value": statistics.get(
                        "failed_reports",
                        0,
                    ),
                },
            ]
        )

        st.divider()

        # -------------------------------------------------
        # Search
        # -------------------------------------------------

        left, right = st.columns(
            [3, 1]
        )

        with left:

            search_text = st.text_input(
                "Search Report",
                placeholder=(
                    "Report ID, Patient, File..."
                ),
            )

        with right:

            status_filter = st.selectbox(
                "Status",
                [
                    "All",
                    "Completed",
                    "Processing",
                    "Failed",
                ],
            )

        st.divider()

        # -------------------------------------------------
        # Reports
        # -------------------------------------------------

        try:

            reports = (
                report_service.get_all_reports(
                    search=search_text,
                    status=status_filter,
                )
            )

            dataframe = pd.DataFrame(
                reports
            )

        except Exception:

            dataframe = pd.DataFrame()

        if dataframe.empty:

            notifications.info(
                "No reports available."
            )

            footer.render()

            return

        datagrid.show(
            dataframe=dataframe,
            title="OCR Reports",
            height=350,
        )

        st.divider()

        selected_report = st.selectbox(
            "Select Report",
            dataframe[
                "Report ID"
            ].tolist(),
        )

        report = (
            report_service.get_report(
                selected_report
            )
        )

        st.divider()
        
                # -------------------------------------------------
        # Report Details
        # -------------------------------------------------

        st.subheader(
            "Report Details"
        )

        if report:

            details_df = pd.DataFrame(
                list(report.items()),
                columns=[
                    "Field",
                    "Value",
                ],
            )

            datagrid.show(
                dataframe=details_df,
                height=260,
            )

        else:

            notifications.warning(
                "Unable to load report details."
            )

        st.divider()

        # -------------------------------------------------
        # OCR Summary
        # -------------------------------------------------

        st.subheader(
            "OCR Summary"
        )

        summary = {}

        try:

            summary = (
                report_service.get_summary(
                    selected_report
                )
            )

        except Exception:

            summary = {}

        if summary:

            summary_df = pd.DataFrame(
                list(summary.items()),
                columns=[
                    "Metric",
                    "Value",
                ],
            )

            datagrid.show(
                dataframe=summary_df,
                height=220,
            )

        else:

            st.info(
                "OCR summary is not available."
            )

        st.divider()

        # -------------------------------------------------
        # Validation
        # -------------------------------------------------

        st.subheader(
            "Validation"
        )

        try:

            validation = (
                report_service.validate_report(
                    selected_report
                )
            )

        except Exception:

            validation = {
                "valid": False,
                "errors": [
                    "Validation unavailable."
                ],
            }

        if validation.get(
            "valid",
            False,
        ):

            notifications.success(
                "Report validation passed."
            )

        else:

            notifications.warning(
                "Validation issues detected."
            )

            errors = validation.get(
                "errors",
                [],
            )

            if errors:

                st.error(
                    "\n".join(errors)
                )

        st.divider()

        # -------------------------------------------------
        # Export
        # -------------------------------------------------

        st.subheader(
            "Export Report"
        )

        export_format = st.selectbox(
            "Export Format",
            [
                "Excel",
                "CSV",
                "JSON",
                "PDF",
            ],
        )

        st.divider()

        # -------------------------------------------------
        # Actions
        # -------------------------------------------------

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            if st.button(
                "👁 Preview",
                use_container_width=True,
            ):

                try:

                    with progress.spinner(
                        "Preparing preview..."
                    ):

                        report_service.preview_report(
                            selected_report
                        )

                    notifications.success(
                        "Preview generated."
                    )

                except Exception as ex:

                    notifications.error(
                        str(ex)
                    )

        with col2:

            if st.button(
                "📤 Export",
                use_container_width=True,
            ):

                try:

                    with progress.spinner(
                        "Exporting report..."
                    ):

                        exported_file = (
                            report_service.export_report(
                                report_id=selected_report,
                                export_format=export_format.lower(),
                            )
                        )

                    notifications.success(
                        f"Report exported successfully.\n\n{exported_file}"
                    )

                except Exception as ex:

                    notifications.error(
                        str(ex)
                    )
                    
        with col3:
            if st.button(
                "🗑 Delete",
                use_container_width=True,
            ):

                try:
                    with progress.spinner(
                        "Deleting report..."
                    ):

                        report_service.delete_report(
                            selected_report
                        )

                    notifications.success(
                        "Report deleted successfully."
                    )

                    st.rerun()

                except Exception as ex:

                    notifications.error(
                        str(ex)
                    )

        with col4:

            if st.button(
                "🔄 Refresh",
                use_container_width=True,
            ):

                st.rerun()

        st.divider()

        # -------------------------------------------------
        # Recent Reports
        # -------------------------------------------------

        st.subheader(
            "Recent Reports"
        )

        try:

            recent_reports = (
                report_service.get_recent_reports()
            )

            recent_df = pd.DataFrame(
                recent_reports
            )

        except Exception:

            recent_df = pd.DataFrame()

        if recent_df.empty:

            st.info(
                "No recent reports available."
            )

        else:

            datagrid.show(
                dataframe=recent_df,
                title="Recent Reports",
                height=260,
            )

        st.divider()

        # -------------------------------------------------
        # Report Storage
        # -------------------------------------------------

        st.subheader(
            "Storage Information"
        )

        try:

            storage = (
                report_service.storage_summary()
            )

        except Exception:

            storage = {}

        if storage:

            storage_df = pd.DataFrame(
                list(storage.items()),
                columns=[
                    "Property",
                    "Value",
                ],
            )

            datagrid.show(
                dataframe=storage_df,
                height=180,
            )

        st.divider()

        footer.render()


reports = Reports()

def show_reports():
    reports.render()