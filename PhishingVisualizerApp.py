# PhishingVisualizerApp.py
# wxPython main window for the Website Phishing Dataset Visualizer

import wx
from data_loader import load_data, count_results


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

        # Layout
        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.AddStretchSpacer(1)
        sizer.Add(title, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer.Add(open_btn, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer.Add(self.status, 0, wx.ALIGN_CENTER | wx.ALL, 10)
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


if __name__ == "__main__":
    app = wx.App()
    PhishingVisualizerApp()
    app.MainLoop()