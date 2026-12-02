# PhishingVisualizerApp.py
# wxPython main window for the Website Phishing Dataset Visualizer

import wx
import numpy as np
import matplotlib.pyplot as plt
from data_loader import load_data, count_results, feature_averages


class PhishingVisualizerApp(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Website Phishing Dataset Visualizer", size=(820, 520))
        self.panel = wx.Panel(self)
        self.df = None          # the dataset will be stored here after loading

        # Title label
        title = wx.StaticText(self.panel, label="Website Phishing Dataset Visualizer")
        font = title.GetFont()
        font.PointSize += 6
        font = font.Bold()
        title.SetFont(font)

        # Open button
        open_btn = wx.Button(self.panel, label="Open Phishing Dataset...")
        open_btn.Bind(wx.EVT_BUTTON, self.on_open)

        # Status label
        self.status = wx.StaticText(self.panel, label="No dataset loaded yet.")

        # Chart buttons
        bar_btn = wx.Button(self.panel, label="Show Website Counts (Bar Chart)")
        bar_btn.Bind(wx.EVT_BUTTON, self.on_bar_chart)

        feature_btn = wx.Button(self.panel, label="Compare Features (Grouped Bar Chart)")
        feature_btn.Bind(wx.EVT_BUTTON, self.on_feature_chart)

        # Layout
        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.AddStretchSpacer(1)
        sizer.Add(title, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer.Add(open_btn, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer.Add(self.status, 0, wx.ALIGN_CENTER | wx.ALL, 10)

        hbox = wx.BoxSizer(wx.HORIZONTAL)     # chart buttons go side by side
        hbox.Add(bar_btn, 0, wx.RIGHT, 8)
        hbox.Add(feature_btn, 0)
        sizer.Add(hbox, 0, wx.ALIGN_CENTER | wx.ALL, 10)

        sizer.AddStretchSpacer(2)
        self.panel.SetSizer(sizer)

        self.Centre()
        self.Show()

    def on_open(self, _):
        # Let the user pick a CSV file
        with wx.FileDialog(
            self,
            "Open Phishing CSV",
            wildcard="CSV files (*.csv)|*.csv",
            style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST,
        ) as dlg:
            if dlg.ShowModal() != wx.ID_OK:
                return
            path = dlg.GetPath()

        try:
            self.df = load_data(path)
            counts = count_results(self.df)
            self.status.SetLabel(
                f"Loaded {len(self.df)} websites  |  "
                f"Legitimate: {counts['Legitimate']}  |  "
                f"Suspicious: {counts['Suspicious']}  |  "
                f"Phishing: {counts['Phishing']}"
            )
            self.panel.Layout()     # re-center the label after its text changed
        except Exception as e:
            wx.MessageBox(f"Could not load file:\n{e}", "Error", wx.OK | wx.ICON_ERROR)

    def has_data(self):
        # Return True if a dataset is loaded, otherwise show a warning and return False
        if self.df is None:
            wx.MessageBox("Please open the phishing dataset first.", "No Data",
                          wx.OK | wx.ICON_WARNING)
            return False
        return True

    def on_bar_chart(self, _):
        if not self.has_data():
            return

        try:
            counts = count_results(self.df)
            labels = list(counts.keys())        # ['Legitimate', 'Suspicious', 'Phishing']
            values = list(counts.values())      # [548, 103, 702]
            colors = ['tab:green', 'tab:orange', 'tab:red']

            plt.figure(figsize=(7.5, 5.0))
            plt.bar(labels, values, color=colors, edgecolor='black')
            plt.title("Website Phishing Dataset: Number of Websites by Result")
            plt.xlabel("Result")
            plt.ylabel("Number of Websites")
            plt.grid(axis='y', linestyle='--', alpha=0.5)

            # label each bar with its number
            for x, v in zip(labels, values):
                plt.text(x, v + 5, str(v), ha='center', va='bottom')

            plt.tight_layout()
            plt.savefig("bar_chart.png", bbox_inches="tight")   # save BEFORE show
            plt.show()
        except Exception as e:
            wx.MessageBox(f"Could not draw the chart:\n{e}", "Error", wx.OK | wx.ICON_ERROR)

    def on_feature_chart(self, _):
        if not self.has_data():
            return

        try:
            features, legit_avg, phish_avg = feature_averages(self.df)
            x = np.arange(len(features))        # positions 0, 1, 2, ... 8
            width = 0.4                         # width of each bar

            plt.figure(figsize=(10, 5.5))
            plt.bar(x - width / 2, legit_avg, width, color='tab:green',
                    edgecolor='black', label='Legitimate')
            plt.bar(x + width / 2, phish_avg, width, color='tab:red',
                    edgecolor='black', label='Phishing')
            plt.xticks(x, features, rotation=30, ha='right')
            plt.axhline(0, color='black', linewidth=0.8)    # line at 0
            plt.ylim(-1, 1)
            plt.title("Average Feature Value: Legitimate vs Phishing Websites")
            plt.xlabel("Feature")
            plt.ylabel("Average Value (-1 to 1)")
            plt.grid(axis='y', linestyle='--', alpha=0.5)
            plt.legend()

            plt.tight_layout()
            plt.savefig("feature_chart.png", bbox_inches="tight")   # save BEFORE show
            plt.show()
        except Exception as e:
            wx.MessageBox(f"Could not draw the chart:\n{e}", "Error", wx.OK | wx.ICON_ERROR)


if __name__ == "__main__":
    app = wx.App()
    PhishingVisualizerApp()
    app.MainLoop()