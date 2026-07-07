"""
=========================================================
LabVisionAI
Exporter

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Export OCR results into multiple formats.
=========================================================
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


class Exporter:
    """Export OCR results."""

    def __init__(self) -> None:

        self.supported_formats = (
            "csv",
            "excel",
            "json",
        )

    # =====================================================
    # CSV
    # =====================================================

    def to_csv(
        self,
        dataframe: pd.DataFrame,
        output_path: str | Path,
    ) -> Path:
        """
        Export DataFrame to CSV.
        """

        output_path = Path(output_path)

        dataframe.to_csv(
            output_path,
            index=False,
        )

        return output_path

    # =====================================================
    # Excel
    # =====================================================

    def to_excel(
        self,
        dataframe: pd.DataFrame,
        output_path: str | Path,
        sheet_name: str = "OCR Results",
    ) -> Path:
        """
        Export DataFrame to Excel.
        """

        output_path = Path(output_path)

        with pd.ExcelWriter(
            output_path,
            engine="openpyxl",
        ) as writer:

            dataframe.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False,
            )

        return output_path

    # =====================================================
    # JSON
    # =====================================================

    def to_json(
        self,
        dataframe: pd.DataFrame,
        output_path: str | Path,
    ) -> Path:
        """
        Export DataFrame to JSON.
        """

        output_path = Path(output_path)

        records = dataframe.to_dict(
            orient="records"
        )

        with open(
            output_path,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                records,
                file,
                indent=4,
                ensure_ascii=False,
            )

        return output_path

    # =====================================================
    # Dispatcher
    # =====================================================

    def export(
        self,
        dataframe: pd.DataFrame,
        output_path: str | Path,
        file_format: str,
    ) -> Path:
        """
        Export DataFrame.
        """

        file_format = file_format.lower()

        if file_format == "csv":
            return self.to_csv(
                dataframe,
                output_path,
            )

        if file_format == "excel":
            return self.to_excel(
                dataframe,
                output_path,
            )

        if file_format == "json":
            return self.to_json(
                dataframe,
                output_path,
            )

        raise ValueError(
            f"Unsupported format: {file_format}"
        )

    # =====================================================
    # Information
    # =====================================================

    def formats(
        self,
    ) -> tuple[str, ...]:
        """
        Return supported export formats.
        """

        return self.supported_formats


exporter = Exporter()