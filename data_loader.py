# data_loader.py
# Load the UCI Website Phishing dataset with Pandas and count the results with NumPy

import pandas as pd
import numpy as np

# The 10 columns in phishing.csv (popUpWidnow is spelled this way in the original file)
COLUMNS = ["SFH", "popUpWidnow", "SSLfinal_State", "Request_URL", "URL_of_Anchor",
           "web_traffic", "URL_Length", "age_of_domain", "having_IP_Address", "Result"]

# What the numbers in the Result column mean
RESULT_LABELS = {1: "Legitimate", 0: "Suspicious", -1: "Phishing"}


def load_data(path):
    """Read the CSV file into a DataFrame and check that all columns are there."""
    df = pd.read_csv(path)
    for col in COLUMNS:
        if col not in df.columns:
            raise ValueError(f"CSV must contain the column '{col}'.")
    return df


def count_results(df):
    """Count how many websites are Legitimate, Suspicious and Phishing."""
    results = df["Result"].to_numpy()          # turn the column into a NumPy array
    counts = {}
    for value in [1, 0, -1]:
        counts[RESULT_LABELS[value]] = int(np.sum(results == value))
    return counts


def main():
    try:
        df = load_data("phishing.csv")
        print("Shape (rows, columns):", df.shape)
        print()
        print("First 5 rows:")
        print(df.head())
        print()

        counts = count_results(df)
        total = len(df)
        print("Website counts:")
        for label in counts:
            percent = np.round(counts[label] / total * 100, 1)
            print(f"{label}: {counts[label]} ({percent}%)")
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()