"""
=========================================================
LabVisionAI
Model Training

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Train object detection models.
=========================================================
"""

from __future__ import annotations

import streamlit as st

from src.services.dataset_service import dataset_service
from src.services.training_service import training_service
from src.ui.components.footer import footer
from src.ui.components.metrics import metrics
from src.ui.components.navbar import navbar
from src.ui.components.notifications import notifications
from src.ui.components.progress import progress


class ModelTraining:
    """Model Training page."""

    @staticmethod
    def render() -> None:

        navbar.render(
            page_title="Model Training"
        )

        st.title("YOLO Model Training")

        st.markdown(
            """
Configure all training parameters for a custom
YOLO model and start the training pipeline.
"""
        )

        st.divider()

        # -------------------------------------------------
        # Dataset Selection
        # -------------------------------------------------

        try:

            datasets = (
                dataset_service.get_dataset_names()
            )

        except Exception:

            datasets = []

        if not datasets:

            notifications.warning(
                "No datasets available. Please create a dataset first."
            )

            footer.render()
            return

        st.subheader("Dataset Configuration")

        left, right = st.columns(2)

        with left:

            dataset = st.selectbox(
                "Dataset",
                datasets,
            )

            base_model = st.selectbox(
                "Base YOLO Model",
                [
                    "yolov8n.pt",
                    "yolov8s.pt",
                    "yolov8m.pt",
                    "yolov8l.pt",
                    "yolov8x.pt",
                ],
                index=0,
            )

            model_name = st.text_input(
                "Model Name",
                value="LabVisionAI_Model",
            )

            version = st.text_input(
                "Version",
                value="v1.0",
            )

        with right:

            epochs = st.number_input(
                "Epochs",
                min_value=1,
                max_value=1000,
                value=100,
            )

            batch_size = st.selectbox(
                "Batch Size",
                [
                    4,
                    8,
                    16,
                    32,
                    64,
                ],
                index=2,
            )

            image_size = st.selectbox(
                "Image Size",
                [
                    320,
                    416,
                    512,
                    640,
                    768,
                ],
                index=3,
            )

        st.divider()

        # -------------------------------------------------
        # Optimizer Configuration
        # -------------------------------------------------

        st.subheader("Optimizer")

        col1, col2 = st.columns(2)

        with col1:

            optimizer = st.selectbox(
                "Optimizer",
                [
                    "auto",
                    "SGD",
                    "Adam",
                    "AdamW",
                    "RMSProp",
                ],
            )

            learning_rate = st.number_input(
                "Learning Rate",
                min_value=0.00001,
                max_value=1.0,
                value=0.01,
                format="%.5f",
            )

            patience = st.number_input(
                "Early Stopping Patience",
                min_value=1,
                max_value=500,
                value=50,
            )

        with col2:

            workers = st.number_input(
                "Workers",
                min_value=1,
                max_value=32,
                value=8,
            )

            device = st.selectbox(
                "Training Device",
                [
                    "auto",
                    "cpu",
                    "0",
                ],
            )

            confidence = st.slider(
                "Confidence Threshold",
                0.10,
                1.00,
                0.50,
                0.05,
            )

        st.divider()

        # -------------------------------------------------
        # Advanced Settings
        # -------------------------------------------------

        with st.expander(
            "Advanced Training Settings",
            expanded=False,
        ):

            cache = st.checkbox(
                "Cache Dataset",
                value=False,
            )

            pretrained = st.checkbox(
                "Use Pretrained Weights",
                value=True,
            )

            resume = st.checkbox(
                "Resume Existing Training",
                value=False,
            )

            save = st.checkbox(
                "Save Checkpoints",
                value=True,
            )

            plots = st.checkbox(
                "Generate Training Plots",
                value=True,
            )

            verbose = st.checkbox(
                "Verbose Output",
                value=True,
            )

        st.divider()

        # -------------------------------------------------
        # Training Summary
        # -------------------------------------------------

        st.subheader(
            "Training Configuration"
        )

        summary = {
            "Dataset": dataset,
            "Base Model": base_model,
            "Model Name": model_name,
            "Version": version,
            "Epochs": epochs,
            "Batch Size": batch_size,
            "Image Size": image_size,
            "Optimizer": optimizer,
            "Learning Rate": learning_rate,
            "Device": device,
            "Workers": workers,
        }

        for key, value in summary.items():

            left, right = st.columns([2, 3])

            with left:
                st.write(f"**{key}**")

            with right:
                st.write(value)

        st.divider()
        
        # -------------------------------------------------
        # Start Training
        # -------------------------------------------------

        if st.button(
            "🚀 Start Training",
            use_container_width=True,
            type="primary",
        ):
            try:
                # Create the progress bar
                progress_bar = progress.bar(
                    0,
                    "Initializing training..."
                )

                with progress.spinner(
                    "Preparing training pipeline..."
                ):

                    result = training_service.train(
                        dataset_name=dataset,
                        base_model=base_model,
                        model_name=model_name,
                        version=version,
                        epochs=epochs,
                        batch_size=batch_size,
                        image_size=image_size,
                        learning_rate=learning_rate,
                        optimizer=optimizer,
                        patience=patience,
                        workers=workers,
                        confidence=confidence,
                        device=device,
                        cache=cache,
                        pretrained=pretrained,
                        resume=resume,
                        save=save,
                        plots=plots,
                        verbose=verbose,
                    )

                # Update the same progress bar
                progress_bar.progress(
                    1.0,
                    text="Training completed."
                )

                notifications.success(
                    "Training completed successfully."
                )

                st.divider()

                st.subheader(
                    "Training Results"
                )

                metrics.training_metrics(
                    epochs=result.get(
                        "epochs",
                        epochs,
                    ),
                    map_score=result.get(
                        "mAP50",
                        0.0,
                    ),
                    precision=result.get(
                        "precision",
                        0.0,
                    ),
                    recall=result.get(
                        "recall",
                        0.0,
                    ),
                )

                st.divider()

                col1, col2 = st.columns(2)

                with col1:

                    st.success(
                        "Best model saved successfully."
                    )

                    st.text_input(
                        "Best Weights",
                        value=result.get(
                            "best_weights",
                            "",
                        ),
                        disabled=True,
                    )

                with col2:

                    st.info(
                        "Latest checkpoint"
                    )

                    st.text_input(
                        "Last Weights",
                        value=result.get(
                            "last_weights",
                            "",
                        ),
                        disabled=True,
                    )

                if result.get(
                    "model_directory"
                ):

                    st.text_input(
                        "Model Directory",
                        value=result[
                            "model_directory"
                        ],
                        disabled=True,
                    )

                if result.get("plots"):

                    st.divider()

                    st.subheader(
                        "Training Plots"
                    )

                    for plot in result[
                        "plots"
                    ]:

                        st.image(
                            plot,
                            use_container_width=True,
                        )

                if result.get("logs"):

                    st.divider()

                    with st.expander(
                        "Training Logs",
                        expanded=False,
                    ):

                        st.code(
                            result["logs"],
                            language="text",
                        )

                if result.get(
                    "summary"
                ):

                    st.divider()

                    with st.expander(
                        "Training Summary",
                        expanded=True,
                    ):

                        st.json(
                            result["summary"]
                        )

            except Exception as ex:

                notifications.error(
                    str(ex)
                )

                st.exception(ex)

        footer.render()

model_training = ModelTraining()

def show_model_training():
    model_training.render()