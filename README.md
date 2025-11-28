# CyberSight - Advanced Network Traffic Monitor

**What it is**
CyberSight is a local network traffic monitoring dashboard built with Python.
It captures packets with `scapy`, analyzes simple metrics, and shows a PyQt5 dashboard
with live charts (matplotlib) and an alerts panel.

**Files**
- `main.py` - starts sniffer thread and launches the GUI
- `monitor.py` - captures packets and updates shared stats
- `gui.py` - PyQt5 dashboard (charts, table, alerts)
- `charts.py` - matplotlib-based chart widgets for PyQt5
- `alerts.py` - simple alert detection engine
- `analyzer.py` - helpers to parse packets (light)
- `utils.py` - utility helpers
- `requirements.txt` - Python deps

**Usage**
1. Install dependencies (preferably in a virtualenv):
   ```bash
   pip install -r requirements.txt
   ```
2. Run as root (scapy requires privileges for live capture):
   ```bash
   sudo python3 main.py
   ```

**Notes**
- Running packet capture requires root/admin privileges on most systems.
- On some systems PyQt5 and matplotlib backends may need system packages.
- This project is for learning and defensive monitoring only.
