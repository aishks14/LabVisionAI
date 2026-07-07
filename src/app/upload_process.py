"""
=========================================================
LabVisionAI
Upload & Process

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Upload pathology reports and perform OCR.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from src.core.inference import ocr_pipeline
from src.services.deployment_service import deployment_service
from src.services.report_service import report_service
from src.ui.components.datagrid import datagrid
from src.ui.components.footer import footer
from src.ui.components.navbar import navbar
from src.ui.components.notifications import notifications
from src.ui.components.progress import progress
from src.ui.components.uploader import uploader

# ======================================================
# Upload Directory
# ======================================================

UPLOAD_DIRECTORY = Path("uploads/images")

UPLOAD_DIRECTORY.mkdir(parents=True, exist_ok=True)


def save_uploaded_file(uploaded_file) -> Path:
    """Save uploaded file."""
    destination = UPLOAD_DIRECTORY / uploaded_file.name

    with open(destination, "wb") as output_file:
        output_file.write(uploaded_file.getbuffer())

    return destination


class UploadProcess:
    """Upload & Process page."""

    @staticmethod
    def render() -> None:
        navbar.render(page_title="Upload & Process")

        st.title("Upload & Process Reports")

        st.markdown(
            """
Upload pathology reports, run the OCR pipeline,
review extracted values and export the results.
"""
        )

        st.divider()

        # -------------------------------------------------
        # Deployment Check
        # -------------------------------------------------

        deployment = deployment_service.get_active_deployment()

        if deployment is None:
            notifications.warning("No active model deployment found.")
            footer.render()
            return

        summary = deployment_service.summary()

        left, right = st.columns(2)

        with left:
            st.success("OCR Pipeline Ready")

            st.text_input(
                "Active Model",
                value=summary.get("model_name", ""),
                disabled=True,
            )

        with right:
            st.text_input(
                "Version",
                value=summary.get("version", ""),
                disabled=True,
            )

            st.text_input(
                "Confidence",
                value=str(summary.get("confidence", 0.50)),
                disabled=True,
            )

        st.divider()

        # -------------------------------------------------
        # Upload
        # -------------------------------------------------

        uploaded_files = uploader.upload_reports()

        if not uploaded_files:
            footer.render()
            return

        if not uploader.validate(uploaded_files):
            footer.render()
            return

        uploader.preview(uploaded_files)

        st.divider()

        confidence = st.slider(
            "OCR Confidence Threshold",
            0.10,
            1.00,
            0.50,
            0.05,
        )
        
        if "processed_reports" not in st.session_state:
            st.session_state.processed_reports = []

        st.divider()

        # -------------------------------------------------
        # Process Reports
        # -------------------------------------------------

        st.session_state.processed_reports = []
        successful = 0
        failed = 0
        
        if st.button("🚀 Process Reports", use_container_width=True, type="primary"):

            with progress.spinner("Processing reports..."):
                total_files = len(uploaded_files)

                progress_bar = progress.bar(0, "Initializing OCR...")

                for index, uploaded_file in enumerate(uploaded_files, start=1):
                    progress_bar.progress(
                        index / total_files,
                        text=f"Processing {uploaded_file.name}",
                    )

                    try:
                        saved_file = save_uploaded_file(uploaded_file)

                        result = ocr_pipeline.process(
                            document=saved_file,
                            confidence=confidence,
                        )

                        st.session_state.processed_reports.append(
                            {
                                "filename": uploaded_file.name,
                                "path": saved_file,
                                "result": result,
                            }
                        )

                        successful += 1

                    except Exception as ex:
                        failed += 1
                        notifications.error(f"{uploaded_file.name}: {str(ex)}")

                progress_bar.empty()

            if successful:
                notifications.success(
                    f"{successful} report(s) processed successfully."
                )

            if failed:
                notifications.warning(f"{failed} report(s) failed.")

            st.divider()

        # -------------------------------------------------
        # Display Results
        # -------------------------------------------------
        if st.session_state.processed_reports:
            for index, report in enumerate(
                st.session_state.processed_reports,
                start=1,
            ):
                result = report["result"]

            with st.expander(
                f"Report {index} • {report['filename']}",
                expanded=True,
            ):
                st.subheader("Document Analysis")
                analysis = result.get("analysis", {})

                if analysis:
                    analysis_table = {
                        "File": analysis.get("file_name", ""),
                        "Type": analysis.get("document_type", ""),
                        "Pages": analysis.get("page_count", 0),
                        "Quality": analysis.get("overall_quality", ""),
                        "OCR Score": analysis.get("ocr_score", ""),
                    }

                    datagrid.show(
                        dataframe=pd.DataFrame(
                            list(analysis_table.items()),
                            columns=["Property", "Value"],
                        ),
                        height=220,
                    )

                st.divider()

                if "table" in result and result["table"] is not None:
                    edited_df = datagrid.editor(
                        dataframe=result["table"],
                        title="Extracted Data",
                        key=f"ocr_table_{index}",
                    )

                    datagrid.download_csv(
                        dataframe=edited_df,
                        filename=f"{Path(report['filename']).stem}.csv",
                    )

                    st.divider()

                    # -----------------------------------------
                    # OCR Summary
                    # -----------------------------------------

                    summary = result.get("summary", {})

                    if summary:
                        st.subheader("OCR Summary")

                        summary_df = pd.DataFrame(
                            list(summary.items()),
                            columns=["Metric", "Value"],
                        )

                        datagrid.show(dataframe=summary_df, height=220)

                    # -----------------------------------------
                    # Validation
                    # -----------------------------------------

                    validation_errors = result.get("validation_errors", [])

                    if validation_errors:
                        st.subheader("Validation")

                        for error in validation_errors:
                            notifications.warning(error)

                    else:
                        notifications.success("No validation errors found.")

                    # -----------------------------------------
                    # Save Report
                    # -----------------------------------------

                    try:

                        report_id = report_service.create_report(
                            file_name=report["filename"],
                            file_path=str(report["path"]),
                            analysis=result.get("analysis", {}),
                            extracted_data=result.get("table"),
                            summary=result.get("summary", {}),
                        )

                        notifications.success(
                            f"Report saved successfully.\nReport ID: {report_id}"
                        )

                    except Exception as ex:

                        notifications.error(
                            f"Failed to save report: {ex}"
                        )

            st.divider()

            st.subheader("Processing Summary")

            summary = {
                "Uploaded Files": len(uploaded_files),
                "Processed": successful,
                "Failed": failed,
                "Active Model": deployment.get("model_name", "--"),
                "Model Version": deployment.get("version", "--"),
            }

            summary_df = pd.DataFrame(
                list(summary.items()),
                columns=["Metric", "Value"],
            )

            datagrid.show(dataframe=summary_df, height=220)

        footer.render()

upload_process = UploadProcess()


def show_upload_process() -> None:
    """Compatibility wrapper."""
    upload_process.render()


__all__ = [
    "UploadProcess",
    "upload_process",
    "show_upload_process",
]