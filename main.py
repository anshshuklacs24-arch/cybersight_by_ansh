# main.py
# Start the sniffer thread and launch the PyQt5 dashboard.

import sys
from threading import Thread
from PyQt5.QtWidgets import QApplication
from monitor import start_sniffer
from gui import Dashboard

def start_capture():
    # start_sniffer will run indefinitely; run it in a background thread
    start_sniffer()

if __name__ == '__main__':
    # start sniffer thread
    t = Thread(target=start_capture, daemon=True)
    t.start()

    # start GUI
    app = QApplication(sys.argv)
    win = Dashboard()
    win.show()
    sys.exit(app.exec_())
