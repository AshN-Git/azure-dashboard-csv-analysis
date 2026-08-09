"""Azure Blob Storage data analysis dashboard helpers."""

from __future__ import annotations

import os
from io import StringIO
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv


class BlobDashboard:
    """Connect to a blob container and create simple CSV data reports."""

    def __init__(self) -> None:
        load_dotenv()
        self.connection_string = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
        self.container_name = os.getenv("AZURE_CONTAINER_NAME")

    def list_csv_blobs(self) -> list[str]:
        """Return CSV blob names in the configured container."""
        self._validate_settings()
        return [
            blob.name
            for blob in self._container_client().list_blobs()
            if blob.name.lower().endswith(".csv")
        ]

    def load_csv(self, blob_name: str) -> pd.DataFrame:
        """Download a CSV blob and return it as a DataFrame."""
        self._validate_settings()
        blob_client = self._container_client().get_blob_client(blob_name)
        csv_text = blob_client.download_blob().readall().decode("utf-8")
        return pd.read_csv(StringIO(csv_text))

    @staticmethod
    def summarize_data(data: pd.DataFrame) -> pd.DataFrame:
        """Return descriptive statistics for every column in a dataset."""
        if data.empty:
            raise ValueError("The selected CSV file has no rows to analyse.")
        return data.describe(include="all").transpose()

    @staticmethod
    def create_chart(data: pd.DataFrame, output_path: str | Path) -> Path:
        """Save a line chart for the first numeric column in a dataset."""
        numeric_columns = data.select_dtypes(include="number").columns.tolist()
        if not numeric_columns:
            raise ValueError("The selected CSV file has no numeric column to chart.")

        value_column = numeric_columns[0]
        x_column = data.columns[0]
        figure, axis = plt.subplots(figsize=(9, 5))
        axis.plot(data[x_column].astype(str), data[value_column], marker="o")
        axis.set_title(f"{value_column} by {x_column}")
        axis.set_xlabel(x_column)
        axis.set_ylabel(value_column)
        axis.tick_params(axis="x", rotation=45)
        figure.tight_layout()

        chart_path = Path(output_path)
        figure.savefig(chart_path, dpi=150)
        plt.close(figure)
        return chart_path

    def _container_client(self):
        """Create a client for the configured Azure Blob Storage container."""
        service_client = BlobServiceClient.from_connection_string(self.connection_string)
        return service_client.get_container_client(self.container_name)

    def _validate_settings(self) -> None:
        if not self.connection_string or not self.container_name:
            raise RuntimeError(
                "Set AZURE_STORAGE_CONNECTION_STRING and AZURE_CONTAINER_NAME in .env."
            )
