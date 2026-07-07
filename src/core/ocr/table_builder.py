"""
=========================================================
LabVisionAI
Table Builder

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Build structured tables from OCR output.
=========================================================
"""

from __future__ import annotations

from typing import Any

import pandas as pd


class TableBuilder:
    """Convert OCR records into structured tables."""

    def __init__(self) -> None:

        self._default_columns = [
            "Label",
            "Value",
            "Confidence",
        ]

    # =====================================================
    # Record Conversion
    # =====================================================

    def from_records(
        self,
        records: list[dict],
    ) -> pd.DataFrame:
        """
        Convert OCR records into DataFrame.
        """

        if not records:
            return pd.DataFrame(
                columns=self._default_columns
            )

        rows = []

        for record in records:

            rows.append(
                {
                    "Label": record.get(
                        "label",
                        "",
                    ),
                    "Value": record.get(
                        "text",
                        "",
                    ),
                    "Confidence": round(
                        float(
                            record.get(
                                "confidence",
                                0.0,
                            )
                        ),
                        4,
                    ),
                }
            )

        return pd.DataFrame(rows)

    # =====================================================
    # Dictionary Conversion
    # =====================================================

    def from_dictionary(
        self,
        data: dict[str, Any],
    ) -> pd.DataFrame:
        """
        Convert dictionary to DataFrame.
        """

        rows = []

        for key, value in data.items():

            rows.append(
                {
                    "Label": key,
                    "Value": value,
                }
            )

        return pd.DataFrame(rows)

    # =====================================================
    # DataFrame Utilities
    # =====================================================

    def sort(
        self,
        dataframe: pd.DataFrame,
        column: str = "Label",
    ) -> pd.DataFrame:
        """
        Sort DataFrame.
        """

        if (
            dataframe.empty
            or column not in dataframe.columns
        ):
            return dataframe

        return dataframe.sort_values(
            by=column
        ).reset_index(drop=True)

    def remove_duplicates(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Remove duplicate rows.
        """

        if dataframe.empty:
            return dataframe

        return dataframe.drop_duplicates()

    def fill_missing(
        self,
        dataframe: pd.DataFrame,
        value: str = "",
    ) -> pd.DataFrame:
        """
        Replace missing values.
        """

        return dataframe.fillna(value)

    # =====================================================
    # Statistics
    # =====================================================

    def summary(
        self,
        dataframe: pd.DataFrame,
    ) -> dict:
        """
        Return DataFrame statistics.
        """

        if dataframe.empty:

            return {
                "rows": 0,
                "columns": 0,
                "missing": 0,
            }

        return {
            "rows": len(dataframe),
            "columns": len(
                dataframe.columns
            ),
            "missing": int(
                dataframe.isna().sum().sum()
            ),
        }

    # =====================================================
    # Complete Pipeline
    # =====================================================

    def build(
        self,
        records: list[dict],
    ) -> pd.DataFrame:
        """
        Complete table-building pipeline.
        """

        dataframe = self.from_records(
            records
        )

        dataframe = self.fill_missing(
            dataframe
        )

        dataframe = self.remove_duplicates(
            dataframe
        )

        dataframe = self.sort(
            dataframe
        )

        return dataframe


table_builder = TableBuilder()