# Azure Blob Storage Data Analysis Dashboard

Starter project for loading CSV data from Azure Blob Storage and analysing it with Python.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and replace its placeholder values with your Azure Storage connection string and container name. Keep `.env` private; it is excluded from Git.
4. Run the local sample analysis (this does not use Azure):

   ```powershell
   python main.py
   ```

The command writes a chart named `dashboard_chart.png` in the project folder.

## Azure access

List CSV files in your configured container:

```powershell
python main.py --list
```

Analyse a specific CSV blob:

```powershell
python main.py --blob your-file.csv
```

`BlobDashboard` supplies four dashboard functions: listing CSV blobs, downloading CSV data, generating summary statistics, and saving a chart.
