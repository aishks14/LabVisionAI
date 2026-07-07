"""
=========================================================
LabVisionAI
Document Analyzer

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Analyze document properties before OCR processing.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

from src.core.document.document_parser import (
    document_parser,
)


class DocumentAnalyzer:
    """Analyze document characteristics."""

    # =====================================================
    # Public API
    # =====================================================

    def analyze(
        self,
        file_path: str | Path,
    ) -> dict:
        """
        Analyze an entire document.
        """

        pages = document_parser.parse(
            file_path
        )

        page_analysis = [
            self.analyze_page(page)
            for page in pages
        ]

        document_type = self.document_type(
            page_analysis
        )

        return {
            "file_name": Path(file_path).name,
            "file_type": Path(file_path).suffix.lower(),
            "page_count": len(pages),
            "document_type": document_type,
            "pages": page_analysis,
            "overall_quality": self.overall_quality(
                page_analysis
            ),
            "ocr_score": self.ocr_score(
                page_analysis
            ),
            "recommendations": self.document_recommendations(
                page_analysis
            ),
        }

    # =====================================================
    # Page Analysis
    # =====================================================

    def analyze_page(
        self,
        image: np.ndarray,
    ) -> dict:
        """
        Analyze a single page.
        """

        height, width = image.shape[:2]

        brightness = self.brightness(
            image
        )

        contrast = self.contrast(
            image
        )

        blur = self.blur_score(
            image
        )

        noise = self.noise_score(
            image
        )

        skew = self.skew_angle(
            image
        )

        dpi = self.estimate_dpi(
            image
        )

        quality = self.quality(
            blur
        )

        recommendations = self.page_recommendations(
            quality=quality,
            brightness=brightness,
            contrast=contrast,
            noise=noise,
            skew=skew,
        )

        return {
            "width": width,
            "height": height,
            "orientation": self.orientation(
                image
            ),
            "quality": quality,
            "brightness": brightness,
            "contrast": contrast,
            "blur_score": blur,
            "noise_score": noise,
            "dpi": dpi,
            "skew_angle": skew,
            "is_color": self.is_color(
                image
            ),
            "recommendations": recommendations,
        }

    # =====================================================
    # Quality
    # =====================================================

    def quality(
        self,
        blur_score: float,
    ) -> str:
        """
        Estimate image quality.
        """

        if blur_score >= 250:

            return "Excellent"

        if blur_score >= 150:

            return "Good"

        if blur_score >= 75:

            return "Average"

        return "Poor"

    def blur_score(
        self,
        image: np.ndarray,
    ) -> float:
        """
        Variance of Laplacian.
        """

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        return float(
            cv2.Laplacian(
                gray,
                cv2.CV_64F,
            ).var()
        )

    def noise_score(
        self,
        image: np.ndarray,
    ) -> float:
        """
        Estimate image noise.
        """

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        blurred = cv2.GaussianBlur(
            gray,
            (5, 5),
            0,
        )

        noise = cv2.absdiff(
            gray,
            blurred,
        )

        return float(
            np.mean(noise)
        )
        
    # =====================================================
    # Brightness
    # =====================================================

    def brightness(
        self,
        image: np.ndarray,
    ) -> float:
        """
        Mean image brightness.
        """

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        return float(
            np.mean(gray)
        )

    # =====================================================
    # Contrast
    # =====================================================

    def contrast(
        self,
        image: np.ndarray,
    ) -> float:
        """
        Image contrast.
        """

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        return float(
            gray.std()
        )

    # =====================================================
    # Orientation
    # =====================================================

    def orientation(
        self,
        image: np.ndarray,
    ) -> str:
        """
        Detect page orientation.
        """

        height, width = image.shape[:2]

        if width > height:

            return "Landscape"

        return "Portrait"

    # =====================================================
    # DPI
    # =====================================================

    def estimate_dpi(
        self,
        image: np.ndarray,
    ) -> int:
        """
        Estimate image DPI.
        """

        height, width = image.shape[:2]

        longest_side = max(
            width,
            height,
        )

        if longest_side >= 3500:

            return 600

        if longest_side >= 2400:

            return 300

        if longest_side >= 1600:

            return 200

        return 150

    # =====================================================
    # Skew
    # =====================================================

    def skew_angle(
        self,
        image: np.ndarray,
    ) -> float:
        """
        Estimate page skew angle.
        """

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        edges = cv2.Canny(
            gray,
            50,
            150,
        )

        lines = cv2.HoughLines(
            edges,
            1,
            np.pi / 180,
            200,
        )

        if lines is None:

            return 0.0

        angles = []

        for line in lines:

            rho, theta = line[0]

            angle = (
                theta * 180 / np.pi
            ) - 90

            angles.append(angle)

        return float(
            np.median(angles)
        )

    # =====================================================
    # Color Detection
    # =====================================================

    def is_color(
        self,
        image: np.ndarray,
    ) -> bool:
        """
        Check whether image is color.
        """

        if len(image.shape) < 3:

            return False

        blue, green, red = cv2.split(
            image
        )

        return not (
            np.array_equal(
                blue,
                green,
            )
            and np.array_equal(
                green,
                red,
            )
        )

    # =====================================================
    # Document Classification
    # =====================================================

    def document_type(
        self,
        pages: list[dict],
    ) -> str:
        """
        Predict document category.
        """

        if len(pages) > 3:

            return "Multi-page Report"

        if pages and pages[0]["is_color"]:

            return "Lab Report"

        return "Scanned Document"

    def overall_quality(
        self,
        pages: list[dict],
    ) -> str:
        """
        Return overall document quality.
        """

        ranking = {
            "Poor": 1,
            "Average": 2,
            "Good": 3,
            "Excellent": 4,
        }

        average = (
            sum(
                ranking[
                    page["quality"]
                ]
                for page in pages
            )
            / max(
                len(pages),
                1,
            )
        )

        if average >= 3.5:
            return "Excellent"

        if average >= 2.5:
            return "Good"

        if average >= 1.5:
            return "Average"

        return "Poor"
    
    # =====================================================
    # OCR Readiness
    # =====================================================

    def ocr_score(
        self,
        pages: list[dict],
    ) -> float:
        """
        Calculate an OCR readiness score (0-100).
        """

        if not pages:

            return 0.0

        scores = []

        quality_score = {
            "Poor": 25,
            "Average": 55,
            "Good": 80,
            "Excellent": 100,
        }

        for page in pages:

            score = quality_score.get(
                page["quality"],
                50,
            )

            brightness = page[
                "brightness"
            ]

            contrast = page[
                "contrast"
            ]

            noise = page[
                "noise_score"
            ]

            skew = abs(
                page["skew_angle"]
            )

            if brightness < 70:

                score -= 10

            elif brightness > 220:

                score -= 5

            if contrast < 30:

                score -= 10

            if noise > 25:

                score -= 10

            if skew > 5:

                score -= 5

            score = max(
                0,
                min(
                    100,
                    score,
                ),
            )

            scores.append(score)

        return round(
            sum(scores)
            / len(scores),
            2,
        )

    # =====================================================
    # Recommendations
    # =====================================================

    def page_recommendations(
        self,
        quality: str,
        brightness: float,
        contrast: float,
        noise: float,
        skew: float,
    ) -> list[str]:
        """
        Generate recommendations for a page.
        """

        recommendations = []

        if quality == "Poor":

            recommendations.append(
                "Apply image sharpening."
            )

        if brightness < 80:

            recommendations.append(
                "Increase brightness."
            )

        elif brightness > 220:

            recommendations.append(
                "Reduce brightness."
            )

        if contrast < 30:

            recommendations.append(
                "Enhance contrast."
            )

        if noise > 25:

            recommendations.append(
                "Apply image denoising."
            )

        if abs(skew) > 5:

            recommendations.append(
                "Deskew the document."
            )

        return recommendations

    def document_recommendations(
        self,
        pages: list[dict],
    ) -> list[str]:
        """
        Aggregate document recommendations.
        """

        recommendations = []

        for page in pages:

            recommendations.extend(
                page.get(
                    "recommendations",
                    [],
                )
            )

        return sorted(
            set(recommendations)
        )

    # =====================================================
    # Compatibility
    # =====================================================

    def recommendations(
        self,
        analysis: dict,
    ) -> list[str]:
        """
        Backward-compatible recommendation API.
        """

        if "pages" in analysis:

            return self.document_recommendations(
                analysis["pages"]
            )

        return self.page_recommendations(
            quality=analysis.get(
                "quality",
                "Average",
            ),
            brightness=analysis.get(
                "brightness",
                128,
            ),
            contrast=analysis.get(
                "contrast",
                50,
            ),
            noise=analysis.get(
                "noise_score",
                0,
            ),
            skew=analysis.get(
                "skew_angle",
                0,
            ),
        )

document_analyzer = DocumentAnalyzer()