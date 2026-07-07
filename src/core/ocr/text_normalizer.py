"""
=========================================================
LabVisionAI
Text Normalizer

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Normalize OCR extracted text.
=========================================================
"""

from __future__ import annotations

import re


class TextNormalizer:
    """Normalize OCR extracted text."""

    def __init__(self) -> None:

        self.character_mapping = {
            "|": "I",
            "‘": "'",
            "’": "'",
            "“": '"',
            "”": '"',
        }

    # =====================================================
    # Basic Cleaning
    # =====================================================

    def clean_whitespace(
        self,
        text: str,
    ) -> str:
        """
        Remove extra whitespace.
        """

        return re.sub(
            r"\s+",
            " ",
            text.strip(),
        )

    def normalize_characters(
        self,
        text: str,
    ) -> str:
        """
        Replace common OCR characters.
        """

        for old, new in self.character_mapping.items():
            text = text.replace(old, new)

        return text

    def remove_non_printable(
        self,
        text: str,
    ) -> str:
        """
        Remove non-printable characters.
        """

        return "".join(
            character
            for character in text
            if character.isprintable()
        )

    # =====================================================
    # Numeric Values
    # =====================================================

    def normalize_number(
        self,
        text: str,
    ) -> str:
        """
        Normalize numeric OCR values.
        """

        text = re.sub(
            r"(?<=\d)[Oo](?=\d)",
            "0",
            text,
        )

        text = re.sub(
            r"(?<=\d)[lI](?=\d)",
            "1",
            text,
        )

        return text

    # =====================================================
    # Dates
    # =====================================================

    def normalize_date(
        self,
        text: str,
    ) -> str:
        """
        Normalize common date separators.
        """

        text = text.replace(".", "/")
        text = text.replace("-", "/")

        return text

    # =====================================================
    # Units
    # =====================================================

    def normalize_units(
        self,
        text: str,
    ) -> str:
        """
        Normalize laboratory units.
        """

        replacements = {

            "mg / dl": "mg/dL",
            "mg/dl": "mg/dL",

            "g / dl": "g/dL",
            "g/dl": "g/dL",

            "iu / l": "IU/L",
            "iu/l": "IU/L",

            "cells / ul": "cells/µL",
        }

        lower = text.lower()

        for old, new in replacements.items():

            if old in lower:

                return new

        return text

    # =====================================================
    # General
    # =====================================================

    def normalize(
        self,
        text: str,
    ) -> str:
        """
        Complete normalization pipeline.
        """

        if not text:

            return ""

        text = self.remove_non_printable(text)

        text = self.clean_whitespace(text)

        text = self.normalize_characters(text)

        text = self.normalize_number(text)

        text = self.normalize_date(text)

        text = self.normalize_units(text)

        return text

    def normalize_records(
        self,
        records: list[dict],
    ) -> list[dict]:
        """
        Normalize OCR records.
        """

        normalized = []

        for record in records:

            cleaned = {}

            for key, value in record.items():

                if isinstance(value, str):

                    cleaned[key] = self.normalize(value)

                else:

                    cleaned[key] = value

            normalized.append(cleaned)

        return normalized


text_normalizer = TextNormalizer()