"""
=========================================================
LabVisionAI
Post Processing

Author  : Aishwarya Kumar Singh
Version : 1.0.0

OCR result post-processing utilities.
=========================================================
"""

from __future__ import annotations

import re
from typing import Any

import pandas as pd


class PostProcessor:
    """Post-process OCR results."""

    def clean_text(
        self,
        text: str,
    ) -> str:
        """
        Remove unwanted spaces and characters.
        """

        if not text:
            return ""

        text = text.replace("\n", " ")
        text = text.replace("\t", " ")

        text = re.sub(
            r"\s+",
            " ",
            text,
        )

        return text.strip()

    def normalize_text(
        self,
        text: str,
    ) -> str:
        """
        Normalize OCR text.
        """

        text = self.clean_text(text)

        replacements = {
            "O": "0",
            "l": "1",
            "|": "1",
        }

        for old, new in replacements.items():
            text = text.replace(old, new)

        return text

    def validate_confidence(
        self,
        confidence: float,
    ) -> bool:
        """
        Validate OCR confidence score.
        """

        return 0.0 <= confidence <= 1.0

    def remove_empty_fields(
        self,
        data: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Remove empty values.
        """

        return {
            key: value
            for key, value in data.items()
            if value not in (
                None,
                "",
                [],
                {},
            )
        }

    def dataframe(
        self,
        records: list[dict],
    ) -> pd.DataFrame:
        """
        Convert OCR records into DataFrame.
        """

        if not records:
            return pd.DataFrame()

        return pd.DataFrame(records)

    def validate_dataframe(
        self,
        dataframe: pd.DataFrame,
    ) -> list[str]:
        """
        Validate extracted dataframe.
        """

        errors = []

        if dataframe.empty:

            errors.append(
                "No records extracted."
            )

        if dataframe.isnull().all().all():

            errors.append(
                "All extracted values are empty."
            )

        return errors

    def summarize(
        self,
        dataframe: pd.DataFrame,
    ) -> dict:
        """
        Return summary statistics.
        """

        if dataframe.empty:

            return {
                "rows": 0,
                "columns": 0,
            }

        return {
            "rows": len(dataframe),
            "columns": len(dataframe.columns),
            "missing_values": int(
                dataframe.isna().sum().sum()
            ),
        }

    def process(
        self,
        records: list[dict],
    ) -> dict:
        """
        Complete post-processing pipeline.

        Returns
        -------
        dict
            {
                "table": DataFrame,
                "summary": {},
                "validation_errors": []
            }
        """

        cleaned_records = []

        for record in records:

            cleaned = {}

            for key, value in record.items():

                if isinstance(value, str):

                    cleaned[key] = self.normalize_text(
                        value
                    )

                else:

                    cleaned[key] = value

            cleaned_records.append(cleaned)

        dataframe = self.dataframe(
            cleaned_records
        )

        return {
            "table": dataframe,
            "summary": self.summarize(
                dataframe
            ),
            "validation_errors": self.validate_dataframe(
                dataframe
            ),
        }


postprocessor = PostProcessor()