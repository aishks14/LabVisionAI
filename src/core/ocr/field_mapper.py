"""
=========================================================
LabVisionAI
Field Mapper

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Maps OCR output to standardized laboratory fields.
=========================================================
"""

from __future__ import annotations


class FieldMapper:
    """Maps extracted OCR fields to standardized names."""

    FIELD_MAPPING = {

        # -------------------------------------------------
        # Patient Information
        # -------------------------------------------------

        "patient name": "Patient Name",
        "name": "Patient Name",
        "patient": "Patient Name",

        "age": "Age",
        "gender": "Gender",
        "sex": "Gender",

        "doctor": "Doctor",
        "physician": "Doctor",

        "hospital": "Hospital",

        "sample id": "Sample ID",
        "sample no": "Sample ID",
        "lab id": "Sample ID",

        "date": "Report Date",
        "report date": "Report Date",
        "collection date": "Collection Date",

        # -------------------------------------------------
        # CBC
        # -------------------------------------------------

        "hb": "Hemoglobin",
        "haemoglobin": "Hemoglobin",
        "hemoglobin": "Hemoglobin",

        "wbc": "WBC",
        "total leucocyte count": "WBC",

        "rbc": "RBC",

        "platelet": "Platelets",
        "platelets": "Platelets",

        "hct": "Hematocrit",
        "pcv": "Hematocrit",

        "mcv": "MCV",
        "mch": "MCH",
        "mchc": "MCHC",

        # -------------------------------------------------
        # Sugar
        # -------------------------------------------------

        "glucose": "Glucose",
        "blood sugar": "Glucose",
        "fasting sugar": "Fasting Glucose",

        # -------------------------------------------------
        # Kidney
        # -------------------------------------------------

        "urea": "Urea",
        "creatinine": "Creatinine",
        "uric acid": "Uric Acid",

        # -------------------------------------------------
        # Liver
        # -------------------------------------------------

        "bilirubin": "Bilirubin",
        "sgpt": "ALT",
        "sgot": "AST",
        "alt": "ALT",
        "ast": "AST",

        # -------------------------------------------------
        # Lipid
        # -------------------------------------------------

        "cholesterol": "Cholesterol",
        "hdl": "HDL",
        "ldl": "LDL",
        "triglycerides": "Triglycerides",
    }

    def normalize(
        self,
        field: str,
    ) -> str:
        """
        Normalize field name.
        """

        return field.strip().lower()

    def map_field(
        self,
        field: str,
    ) -> str:
        """
        Map OCR field to standardized name.
        """

        normalized = self.normalize(field)

        return self.FIELD_MAPPING.get(
            normalized,
            field,
        )

    def map_record(
        self,
        record: dict,
    ) -> dict:
        """
        Map a single OCR record.
        """

        mapped = {}

        for key, value in record.items():

            mapped_key = self.map_field(key)

            mapped[mapped_key] = value

        return mapped

    def map_records(
        self,
        records: list[dict],
    ) -> list[dict]:
        """
        Map multiple OCR records.
        """

        return [
            self.map_record(record)
            for record in records
        ]

    def supported_fields(
        self,
    ) -> list[str]:
        """
        Return standardized field names.
        """

        return sorted(
            set(
                self.FIELD_MAPPING.values()
            )
        )


field_mapper = FieldMapper()