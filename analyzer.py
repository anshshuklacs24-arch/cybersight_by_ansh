# analyzer.py
# Small helper functions for formatting packet log entries.

from datetime import datetime

def format_log(packet):
    ts = datetime.now().isoformat(timespec='seconds')
    try:
        src = packet['IP'].src if packet.haslayer('IP') else (packet['ARP'].psrc if packet.haslayer('ARP') else 'Unknown')
        dst = packet['IP'].dst if packet.haslayer('IP') else (packet['ARP'].pdst' if packet.haslayer('ARP') else 'Unknown')
    except Exception:
        src = 'Unknown'
        dst = 'Unknown'
    proto = 'OTHER'
    try:
        if packet.haslayer('TCP'):
            proto = 'TCP'
        elif packet.haslayer('UDP'):
            proto = 'UDP'
        elif packet.haslayer('ICMP') or packet.haslayer('ICMPv6'):
            proto = 'ICMP'
        elif packet.haslayer('ARP'):
            proto = 'ARP'
    except Exception:
        pass
    length = len(packet)
    return f"{ts} | {src} -> {dst} | {proto} | {length} bytes"
