"""
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

# ---- Settings ----
URL = "https://api.github.com/orgs/python/repos"
PARAMS = {"per_page": 100}
RECORDS_KEY = None
RENAME = {"stargazers_count": "stars"}
KEEP = ["name", "language", "stars", "forks",
        "open_issues", "size", "created_at"]
MUST_HAVE = ["name", "stars"]
RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


# ---- The functions ----
def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get data:", error)
        return None


def make_table(data, records_key):
    """Turn the list of records into a pandas table."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")


def tidy_data(df):
    """Rename columns, keep the ones we need, drop rows with missing values."""
    df = df.rename(columns=RENAME)
    df = df[KEEP]
    return df.dropna(subset=MUST_HAVE)


def save_data(df, path):
    """Write the table to a CSV file."""
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print("Saved", len(df), "rows to", path)


if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        table = make_table(data, RECORDS_KEY)
        tidy = tidy_data(table)
        save_data(tidy, RAW_FILE)
