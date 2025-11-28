# alerts.py
# Simple alerting engine that posts messages to a QListWidget passed in.

import time

class AlertEngine:
    def __init__(self, alert_box, cooldown=5):
        self.alert_box = alert_box
        self.cooldown = cooldown
        self._last_alert = {}

    def _can_alert(self, key):
        now = time.time()
        last = self._last_alert.get(key, 0)
        if now - last > self.cooldown:
            self._last_alert[key] = now
            return True
        return False

    def check(self, stats):
        # High PPS spike
        if stats.get("pps",0) > 2000 and self._can_alert("pps_spike"):
            self.alert_box.addItem("⚠ High Traffic Spike detected (pps > 2000)")
        # ICMP flood
        if stats.get("icmp",0) > 500 and self._can_alert("icmp_flood"):
            self.alert_box.addItem("⚠ Possible ICMP Flood detected (icmp count high)")
        # Single IP flooding
        for ip, cnt in list(stats.get("src_ips",{}).items()):
            if cnt > 1000 and self._can_alert(f"ip_{ip}"):
                self.alert_box.addItem(f"⚠ Suspicious IP {ip} sending {cnt} packets")
