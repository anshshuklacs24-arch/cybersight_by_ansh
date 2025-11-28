# gui.py
# PyQt5 dashboard that reads from monitor.stats

from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys
from charts import TrafficChart, ProtocolPieChart
from alerts import AlertEngine
from monitor import stats
from utils import top_n_from_dict

class Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CyberSight - Network Monitor")
        self.setGeometry(100, 50, 1200, 700)

        left = QVBoxLayout()
        right = QVBoxLayout()

        # Charts
        self.traffic_chart = TrafficChart()
        self.protocol_chart = ProtocolPieChart()

        left.addWidget(self.traffic_chart, stretch=3)
        left.addWidget(self.protocol_chart, stretch=2)

        # Top IP table
        self.ip_table = QTableWidget()
        self.ip_table.setColumnCount(2)
        self.ip_table.setHorizontalHeaderLabels(["IP Address","Packets"])
        self.ip_table.horizontalHeader().setStretchLastSection(True)

        right.addWidget(QLabel("Top Source IPs"))
        right.addWidget(self.ip_table)

        # Alerts Panel
        self.alert_box = QListWidget()
        right.addWidget(QLabel("Alerts"))
        right.addWidget(self.alert_box)

        # Summary metrics on top
        self.metrics_bar = QWidget()
        metrics_layout = QHBoxLayout()
        self.lbl_pps = QLabel("PPS: 0")
        self.lbl_bytes = QLabel("Bytes: 0")
        self.lbl_tcp = QLabel("TCP: 0")
        self.lbl_udp = QLabel("UDP: 0")
        metrics_layout.addWidget(self.lbl_pps)
        metrics_layout.addWidget(self.lbl_bytes)
        metrics_layout.addWidget(self.lbl_tcp)
        metrics_layout.addWidget(self.lbl_udp)
        self.metrics_bar.setLayout(metrics_layout)

        # compose layout
        container = QWidget()
        main = QVBoxLayout()
        top = QHBoxLayout()
        top.addWidget(self.metrics_bar)
        main.addLayout(top)
        body = QHBoxLayout()
        body.addLayout(left, 3)
        body.addLayout(right, 1)
        main.addLayout(body)
        container.setLayout(main)
        self.setCentralWidget(container)

        # timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_ui)
        self.timer.start(1000)

        self.alert_engine = AlertEngine(self.alert_box)

    def update_ui(self):
        try:
            pps = stats.get('pps',0)
            self.lbl_pps.setText(f"PPS: {pps}")
            self.lbl_bytes.setText(f"Bytes: {stats.get('bytes',0)}")
            self.lbl_tcp.setText(f"TCP: {stats.get('tcp',0)}")
            self.lbl_udp.setText(f"UDP: {stats.get('udp',0)}")

            self.traffic_chart.update_chart(pps)
            self.protocol_chart.update_chart(stats)

            top_ips = top_n_from_dict(dict(stats.get('src_ips',{})), n=15)
            self.ip_table.setRowCount(len(top_ips))
            for i, (ip, cnt) in enumerate(top_ips.items()):
                self.ip_table.setItem(i, 0, QTableWidgetItem(str(ip)))
                self.ip_table.setItem(i, 1, QTableWidgetItem(str(cnt)))

            # check alerts
            self.alert_engine.check(stats)

            # reset per-second counters (simple approach)
            stats['pps'] = 0
        except Exception:
            pass
