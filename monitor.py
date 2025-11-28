# monitor.py
# Captures packets with scapy and updates a shared stats dict.

from scapy.all import sniff
from collections import defaultdict
from datetime import datetime

stats = {
    "tcp": 0,
    "udp": 0,
    "icmp": 0,
    "arp": 0,
    "other": 0,
    "pps": 0,
    "bytes": 0,
    "src_ips": defaultdict(int),
    "last_reset": datetime.now().isoformat()
}

def _get_src(packet):
    try:
        if packet.haslayer("IP"):
            return packet["IP"].src
        elif packet.haslayer("IPv6"):
            return packet["IPv6"].src
        elif packet.haslayer("ARP"):
            return packet["ARP"].psrc
    except Exception:
        return "Unknown"
    return "Unknown"

def analyze(packet):
    try:
        stats["pps"] += 1
        stats["bytes"] += len(packet)
        src = _get_src(packet)
        stats["src_ips"][src] += 1

        if packet.haslayer("TCP"):
            stats["tcp"] += 1
        elif packet.haslayer("UDP"):
            stats["udp"] += 1
        elif packet.haslayer("ICMP") or packet.haslayer("ICMPv6"):
            stats["icmp"] += 1
        elif packet.haslayer("ARP"):
            stats["arp"] += 1
        else:
            stats["other"] += 1
    except Exception:
        pass

def start_sniffer(iface=None, count=0, store=False):
    """Start sniffing packets. iface=None uses default interface.
       Run this in a background thread.
    """
    sniff(iface=iface, prn=analyze, count=count, store=store)
