"""Read-only decoder for Auctionator's price database (CBOR chunks in the SavedVariables file)."""
import struct
P = "C:/Program Files (x86)/World of Warcraft/_forever_/WTF/Account/91845139#1/SavedVariables/Auctionator.lua"
BS = 92; QUOTE = 34

def _lua_strings(b):
    out = []; i = 0; n = len(b)
    while i < n:
        if b[i] == QUOTE:
            i += 1; buf = bytearray()
            while b[i] != QUOTE:
                c = b[i]
                if c == BS:
                    i += 1; c = b[i]
                    if 48 <= c <= 57:
                        j = i; num = 0
                        while j < i + 3 and 48 <= b[j] <= 57:
                            num = num * 10 + b[j] - 48; j += 1
                        buf.append(num); i = j; continue
                    m = {110: 10, 114: 13, 116: 9, 97: 7, 98: 8, 102: 12, 118: 11}
                    buf.append(m.get(c, c)); i += 1; continue
                buf.append(c); i += 1
            i += 1; out.append(bytes(buf))
        else:
            i += 1
    return out

def _dec(b, i):
    ib = b[i]; mt = ib >> 5; ai = ib & 31; i += 1
    if ai < 24: val = ai
    elif ai == 24: val = b[i]; i += 1
    elif ai == 25: val = struct.unpack(">H", b[i:i+2])[0]; i += 2
    elif ai == 26: val = struct.unpack(">I", b[i:i+4])[0]; i += 4
    elif ai == 27: val = struct.unpack(">Q", b[i:i+8])[0]; i += 8
    else: raise ValueError("ai %d at %d" % (ai, i))
    if mt == 0: return val, i
    if mt == 1: return -1 - val, i
    if mt == 2: return b[i:i+val].decode("latin-1"), i + val
    if mt == 3: return b[i:i+val].decode("utf-8", "replace"), i + val
    if mt == 4:
        a = []
        for _ in range(val):
            v, i = _dec(b, i); a.append(v)
        return a, i
    if mt == 5:
        d = {}
        for _ in range(val):
            k, i = _dec(b, i); v, i = _dec(b, i); d[k] = v
        return d, i
    if mt == 7:
        if ai == 25: return struct.unpack(">e", struct.pack(">H", val))[0], i
        if ai == 26: return struct.unpack(">f", struct.pack(">I", val))[0], i
        if ai == 27: return struct.unpack(">d", struct.pack(">Q", val))[0], i
        return {20: False, 21: True, 22: None}.get(val, val), i
    raise ValueError("mt %d" % mt)

def load():
    """-> (db, newest_day). db[key] = {'m': last seen lowest unit price in copper, 'a': {day: listed}, 'h': {...}, 'l': {...}}"""
    raw = open(P, "rb").read()
    seg = raw[raw.find(b"AUCTIONATOR_PRICE_DATABASE"):raw.find(b"AUCTIONATOR_POSTING_HISTORY")]
    db = {}
    for s in _lua_strings(seg):
        if len(s) < 200: continue
        v, _ = _dec(s, 0)
        db.update({k: x for k, x in v.items() if isinstance(x, dict)})
    days = set()
    for v in db.values():
        for d in (v.get("h") or {}): days.add(int(d))
    return db, max(days)

def price(db, newest, iid):
    """-> (copper, listed, days_old) of the plain item id, or None."""
    v = db.get(str(iid))
    if not v or not v.get("h"): return None
    last = max(int(d) for d in v["h"])
    a = v.get("a") or {}
    return int(v.get("m", 0)), (a.get(str(last)) if isinstance(a, dict) else None), newest - last

def money(c, short=False):
    c = int(round(c)); g, s = c // 10000, c // 100 % 100
    if short and g >= 10: return "%dg" % round(c / 10000.0)
    if g and not s: return "%dg" % g
    return ("%dg %ds" % (g, s)) if g else ("%ds" % s)
