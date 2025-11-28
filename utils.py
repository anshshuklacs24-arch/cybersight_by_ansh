# utils.py
# Small utilities used by the GUI

from collections import OrderedDict

def top_n_from_dict(d, n=10):
    return OrderedDict(sorted(d.items(), key=lambda x: x[1], reverse=True)[:n])
