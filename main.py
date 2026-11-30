# main.py
# Program entry point: start the Website Phishing Dataset Visualizer

import wx
from PhishingVisualizerApp import PhishingVisualizerApp


def main():
    app = wx.App()
    PhishingVisualizerApp()
    app.MainLoop()


if __name__ == "__main__":
    main()