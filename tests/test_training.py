"""
=========================================================
LabVisionAI

Training Tests

Author  : Aishwarya Kumar Singh
Version : 1.0.0
=========================================================
"""

from pathlib import Path

from src.training.augmentation import augmentation
from src.training.dataset_builder import dataset_builder
from src.training.trainer import trainer
from src.training.validator import training_validator


TEST_IMAGE_DIR = Path("annotations/images")
TEST_LABEL_DIR = Path("annotations/labels")
TEST_OUTPUT_DIR = Path("datasets/versions/test_dataset")

CLASS_NAMES = [
    "patient_name",
    "age",
    "gender",
    "doctor",
    "hospital",
]


# =====================================================
# Dataset Builder
# =====================================================

def test_find_images():
    """
    Verify image discovery.
    """

    images = dataset_builder.find_images(
        TEST_IMAGE_DIR
    )

    assert isinstance(images, list)


def test_dataset_validation():
    """
    Verify dataset validation.
    """

    errors = dataset_builder.validate(
        TEST_IMAGE_DIR,
        TEST_LABEL_DIR,
    )

    assert isinstance(errors, list)


def test_dataset_build():
    """
    Verify dataset creation.
    """

    result = dataset_builder.build(
        image_directory=TEST_IMAGE_DIR,
        label_directory=TEST_LABEL_DIR,
        output_directory=TEST_OUTPUT_DIR,
        class_names=CLASS_NAMES,
    )

    assert isinstance(result, dict)

    assert "success" in result


# =====================================================
# Augmentation
# =====================================================

def test_augmentation():
    """
    Verify image augmentation.
    """

    images = dataset_builder.find_images(
        TEST_IMAGE_DIR
    )

    if not images:
        return

    image = augmentation.load(
        images[0]
    )

    augmented = augmentation.augment(
        image
    )

    assert augmented is not None


def test_multiple_augmentations():
    """
    Verify multiple augmentations.
    """

    images = dataset_builder.find_images(
        TEST_IMAGE_DIR
    )

    if not images:
        return

    results = augmentation.augment_multiple(
        images[0],
        count=3,
    )

    assert len(results) == 3


# =====================================================
# Trainer
# =====================================================

def test_model_loading():
    """
    Verify pretrained model loading.
    """

    trainer.load_model()

    assert trainer.model is not None


def test_trainer_summary():
    """
    Verify trainer summary.
    """

    summary = trainer.summary()

    assert isinstance(summary, dict)


# =====================================================
# Validator
# =====================================================

def test_dataset_validator():
    """
    Verify dataset validator.
    """

    result = training_validator.validate_dataset(
        TEST_IMAGE_DIR,
        TEST_LABEL_DIR,
    )

    assert isinstance(result, dict)

    assert "valid" in result


def test_annotation_validator():
    """
    Verify annotation validation.
    """

    labels = list(
        TEST_LABEL_DIR.glob("*.txt")
    )

    if not labels:
        return

    errors = training_validator.validate_annotation(
        labels[0]
    )

    assert isinstance(errors, list)


def test_validation_summary():
    """
    Verify validation summary.
    """

    dataset = training_validator.validate_dataset(
        TEST_IMAGE_DIR,
        TEST_LABEL_DIR,
    )

    summary = training_validator.summary(
        dataset
    )

    assert isinstance(summary, dict)


# =====================================================
# Deployment Readiness
# =====================================================

def test_deployment_ready():
    """
    Verify deployment readiness logic.
    """

    metrics = {
        "mAP50": 0.85,
    }

    assert training_validator.deployment_ready(
        metrics
    ) is True


def test_deployment_not_ready():
    """
    Verify deployment rejection.
    """

    metrics = {
        "mAP50": 0.45,
    }

    assert training_validator.deployment_ready(
        metrics
    ) is False