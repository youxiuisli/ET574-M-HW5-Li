# Website Phishing Dataset Visualizer

**ET574 Homework 5 – Using NumPy, Pandas, Matplotlib, and wxPython**

Author: Qingyun Li

## 1. Project Title and Description

**Website Phishing Dataset Visualizer** is a Python desktop application that loads the **Website Phishing** dataset from the UCI Machine Learning Repository and displays charts that help explain the difference between legitimate and phishing websites.

The user opens the dataset through a wxPython window. The program reads the file with Pandas, calculates statistics with NumPy, and shows the results as Matplotlib charts in pop-up windows.

Phishing is one of the most common cybersecurity threats. This project explores which website features are most useful for telling a phishing website apart from a legitimate one.

- **Dataset:** Website Phishing (UCI Machine Learning Repository, ID 379)
- **Link:** https://archive.ics.uci.edu/dataset/379/website+phishing

## 2. Features

- **Open a dataset file** – Click **Open Phishing Dataset...** to choose a CSV file. After loading, the window shows how many websites are Legitimate, Suspicious, and Phishing.
- **Website counts bar chart** – Click **Show Website Counts (Bar Chart)** to see the number of websites in each class. The chart is also saved as `bar_chart.png` in the folder the program is run from.
- **Feature comparison chart** – Click **Compare Features (Grouped Bar Chart)** to compare the average value of each of the 9 features for Legitimate and Phishing websites. The chart is also saved as `feature_chart.png` in the folder the program is run from.
- **Interactive charts** – Each chart opens in a Matplotlib window with a toolbar for zooming, panning, and saving.
- **Error handling** – The program shows a message box instead of crashing when:
  - a chart button is clicked before a dataset is loaded
  - the selected CSV file is missing a required column
  - the CSV file has no data rows
  - the file contains values other than -1, 0, or 1

### How to use the GUI

1. Run the program. The main window opens.
2. Click **Open Phishing Dataset...** and select `phishing.csv`.
3. Check the website counts shown under the button.
4. Click either chart button to open a chart.
5. Close the chart window to return to the main window.

## 3. Technologies Used

| Library | Purpose |
|---|---|
| **Python 3.10 or newer** | Programming language |
| **wxPython** | Desktop GUI (window, buttons, labels, file dialog, message boxes) |
| **Pandas** | Reading the CSV file into a DataFrame and filtering rows |
| **NumPy** | Counting, averages, rounding, and data validation |
| **Matplotlib** | Bar chart and grouped bar chart |

## 4. Installation Instructions

> wxPython programs must run on a local computer. GitHub Codespaces cannot display wxPython windows.

1. Install Python 3.10 or newer from https://www.python.org/downloads/
2. Clone this repository:
   ```
   git clone https://github.com/youxiuisli/ET574-M-HW5-Li.git
   cd ET574-M-HW5-Li
   ```
3. Install the required libraries:
   ```
   python -m pip install numpy pandas matplotlib wxPython
   ```
4. (Optional) Check that the libraries are installed:
   ```
   python -c "import wx, pandas, numpy, matplotlib; print('OK')"
   ```

## 5. How to Run the Application

From the project folder, run:

```
python main.py
```

Then click **Open Phishing Dataset...** and choose `phishing.csv` in the project folder.

Other commands:

| Command | What it does |
|---|---|
| `python main.py` | Starts the GUI application |
| `python data_loader.py` | Prints the dataset shape, website counts, and feature averages in the terminal |
| `python convert_arff.py` | Converts the original `PhishingData.arff` file to `phishing.csv` (already done) |

### Project structure

```
ET574-M-HW5-Li/
├── main.py                   # Program entry point
├── PhishingVisualizerApp.py  # wxPython window class and Matplotlib charts
├── data_loader.py            # Loads and checks the data (Pandas) and calculates statistics (NumPy)
├── convert_arff.py           # Converts the ARFF file to CSV
├── PhishingData.arff         # Original dataset file from UCI
├── phishing.csv              # Dataset in CSV format (used by the program)
├── bar_chart.png             # Saved website counts chart
├── feature_chart.png         # Saved feature comparison chart
├── .gitignore
└── README.md
```

## 6. Dataset Information

- **Name:** Website Phishing
- **Source:** UCI Machine Learning Repository – https://archive.ics.uci.edu/dataset/379/website+phishing
- **Creator:** Neda Abdelhamid (2014)
- **License:** CC BY 4.0
- **Citation:** Abdelhamid, N. (2014). Website Phishing [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5B301

The dataset contains **1,353 websites**. Phishing websites were collected from PhishTank, and legitimate websites were collected from Yahoo and other website directories. Each row is one website with 9 features and 1 result column.

The UCI page does not describe each feature in detail, so the descriptions below are short general explanations of each feature name.

| Column | Description |
|---|---|
| `SFH` | Server Form Handler – where the page's forms send their data |
| `popUpWidnow` | Whether the page uses pop-up windows (the name is spelled this way in the original file) |
| `SSLfinal_State` | Whether the site's HTTPS (SSL) certificate is trustworthy |
| `Request_URL` | Whether images and other objects are loaded from another domain |
| `URL_of_Anchor` | Whether links on the page point to other domains |
| `web_traffic` | How much traffic the website receives |
| `URL_Length` | Length of the URL |
| `age_of_domain` | How long ago the domain was registered |
| `having_IP_Address` | Whether the URL uses an IP address instead of a domain name |
| `Result` | **1 = Legitimate, 0 = Suspicious, -1 = Phishing** |

Every value in the dataset is -1, 0, or 1.

**Website counts:**

| Result | Count | Percent |
|---|---|---|
| Legitimate (1) | 548 | 40.5% |
| Suspicious (0) | 103 | 7.6% |
| Phishing (-1) | 702 | 51.9% |

The original file is in ARFF format. `convert_arff.py` converts it to `phishing.csv` so that Pandas can read it with `pd.read_csv()`.

### What the charts show

![Website counts](bar_chart.png)

![Feature comparison](feature_chart.png)

- **SFH** and **SSLfinal_State** show the biggest difference between legitimate and phishing websites, so they are the most useful features for detecting phishing in this dataset.
- **having_IP_Address** shows almost no difference between the two groups.
- Note: the UCI description says feature values use 1 = legitimate and -1 = phishy. In the actual data, most features show the opposite direction (phishing websites have higher averages). The `Result` column matches the description (548 / 103 / 702), so the chart only compares how far apart the two groups are and does not assume a direction.