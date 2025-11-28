# charts.py
# Matplotlib-based widgets for PyQt5

import matplotlib
matplotlib.use("QT5Agg")
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure

class TrafficChart(FigureCanvasQTAgg):
    def __init__(self, parent=None, max_points=60):
        fig = Figure(figsize=(5,2))
        super().__init__(fig)
        self.ax = fig.add_subplot(111)
        self.data = []
        self.max_points = max_points

    def update_chart(self, pps):
        try:
            self.data.append(pps)
            if len(self.data) > self.max_points:
                self.data.pop(0)
            self.ax.clear()
            self.ax.plot(self.data)
            self.ax.set_ylabel("PPS")
            self.ax.set_xlabel("Time (s)")
            self.ax.set_title("Packets Per Second")
            self.draw()
        except Exception:
            pass

class ProtocolPieChart(FigureCanvasQTAgg):
    def __init__(self, parent=None):
        fig = Figure(figsize=(4,3))
        super().__init__(fig)
        self.ax = fig.add_subplot(111)

    def update_chart(self, stats):
        try:
            self.ax.clear()
            labels = []
            values = []
            for k in ("tcp","udp","icmp","arp","other"):
                labels.append(k.upper())
                values.append(stats.get(k,0))
            total = sum(values)
            if total == 0:
                # show empty chart
                self.ax.text(0.5,0.5, "No data", horizontalalignment='center', verticalalignment='center')
            else:
                self.ax.pie(values, labels=labels, autopct='%1.1f%%')
            self.ax.set_title("Protocol Distribution")
            self.draw()
        except Exception:
            pass
