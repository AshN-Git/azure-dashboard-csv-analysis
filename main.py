"""Run a CSV analysis from Azure Blob Storage or the local sample file."""

import argparse
from pathlib import Path

import pandas as pd

from dashboard import BlobDashboard


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Analyse a CSV data file.")
    parser.add_argument(
        "--list",
        action="store_true",
        help="List CSV files available in your Azure Blob Storage container.",
    )
    parser.add_argument(
        "--blob",
        help="Name of a CSV blob to download and analyse.",
    )
    return parser.parse_args()


def analyse_data(data: pd.DataFrame, source_name: str) -> None:
    dashboard = BlobDashboard()
    print(f"\nAnalysis for: {source_name}\n")
    print(dashboard.summarize_data(data).to_string())

    chart_path = dashboard.create_chart(data, Path("dashboard_chart.png"))
    print(f"\nChart saved to: {chart_path.resolve()}")


def main() -> None:
    arguments = parse_arguments()
    dashboard = BlobDashboard()

    if arguments.list:
        csv_blobs = dashboard.list_csv_blobs()
        print("CSV files in Azure Blob Storage:")
        print("\n".join(csv_blobs) if csv_blobs else "No CSV files found.")
        return

    if arguments.blob:
        analyse_data(dashboard.load_csv(arguments.blob), arguments.blob)
        return

    sample_file = Path(__file__).with_name("sample_data.csv")
    analyse_data(pd.read_csv(sample_file), sample_file.name)


if __name__ == "__main__":
    main()
