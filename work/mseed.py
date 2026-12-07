"""Minimal miniSEED v2 reader (Steim-1 / Steim-2 / int32 / int16), stdlib + numpy only.

read(path_or_bytes) -> list of traces {net, sta, loc, cha, t0 (POSIX s), fs, data (np.int64)}
Contiguous records of the same channel are merged.
"""
import calendar
import struct
import numpy as np


def _btime(b):
    year, doy, hh, mm, ss, _, frac = struct.unpack(">HHBBBBH", b)
    t = calendar.timegm((year, 1, 1, 0, 0, 0)) + (doy - 1) * 86400 + hh * 3600 + mm * 60 + ss + frac * 1e-4
    return t


def _rate(factor, mult):
    if factor > 0 and mult > 0:
        return factor * mult
    if factor > 0 and mult < 0:
        return -factor / mult
    if factor < 0 and mult > 0:
        return -mult / factor
    if factor < 0 and mult < 0:
        return 1.0 / (factor * mult)
    return 0.0


def _sext(v, bits):
    m = 1 << (bits - 1)
    return (v & ((1 << bits) - 1) ^ m) - m


def _steim(buf, nsamp, version, little=False):
    fmt = "<16I" if little else ">16I"
    diffs = []
    x0 = None
    for f in range(len(buf) // 64):
        w = struct.unpack(fmt, buf[f * 64:(f + 1) * 64])
        ctrl = w[0]
        for i in range(1, 16):
            c = (ctrl >> (30 - 2 * i)) & 3
            word = w[i]
            if f == 0 and i == 1:
                x0 = _sext(word, 32)
                continue
            if f == 0 and i == 2:
                continue  # Xn
            if c == 0:
                continue
            if version == 1:
                if c == 1:
                    diffs += [_sext(word >> s, 8) for s in (24, 16, 8, 0)]
                elif c == 2:
                    diffs += [_sext(word >> 16, 16), _sext(word, 16)]
                else:
                    diffs.append(_sext(word, 32))
            else:
                if c == 1:
                    diffs += [_sext(word >> s, 8) for s in (24, 16, 8, 0)]
                elif c == 2:
                    d = word >> 30
                    if d == 1:
                        diffs.append(_sext(word, 30))
                    elif d == 2:
                        diffs += [_sext(word >> 15, 15), _sext(word, 15)]
                    elif d == 3:
                        diffs += [_sext(word >> 20, 10), _sext(word >> 10, 10), _sext(word, 10)]
                else:
                    d = word >> 30
                    if d == 0:
                        diffs += [_sext(word >> s, 6) for s in (24, 18, 12, 6, 0)]
                    elif d == 1:
                        diffs += [_sext(word >> s, 5) for s in (25, 20, 15, 10, 5, 0)]
                    elif d == 2:
                        diffs += [_sext(word >> s, 4) for s in (24, 20, 16, 12, 8, 4, 0)]
    d = np.array(diffs[:nsamp], dtype=np.int64)
    if len(d) == 0:
        return d
    d[0] = 0
    return x0 + np.cumsum(d)


def read(src):
    raw = open(src, "rb").read() if isinstance(src, str) else src
    recs = []
    pos = 0
    while pos + 48 <= len(raw):
        h = raw[pos:pos + 48]
        sta = h[8:13].decode(errors="ignore").strip()
        loc = h[13:15].decode(errors="ignore").strip()
        cha = h[15:18].decode(errors="ignore").strip()
        net = h[18:20].decode(errors="ignore").strip()
        t0 = _btime(h[20:30])
        nsamp, fac, mul = struct.unpack(">Hhh", h[30:36])
        nblk = h[39]
        tcorr = struct.unpack(">i", h[40:44])[0]
        doff, boff = struct.unpack(">HH", h[44:48])
        enc, worder, reclen = 11, 1, 512
        b = boff
        while b and b + 4 <= len(raw) - pos:
            btype, bnext = struct.unpack(">HH", raw[pos + b:pos + b + 4])
            if btype == 1000:
                enc, worder, rexp = raw[pos + b + 4], raw[pos + b + 5], raw[pos + b + 6]
                reclen = 1 << rexp
            if bnext == 0 or bnext == b:
                break
            b = bnext
        flags = h[36]
        if not (flags & 0x02):
            t0 += tcorr * 1e-4
        body = raw[pos + doff:pos + reclen]
        if enc in (10, 11):
            data = _steim(body, nsamp, 1 if enc == 10 else 2, little=(worder == 0))
        elif enc == 3:
            data = np.frombuffer(body[:4 * nsamp], dtype=">i4" if worder else "<i4").astype(np.int64)
        elif enc == 1:
            data = np.frombuffer(body[:2 * nsamp], dtype=">i2" if worder else "<i2").astype(np.int64)
        else:
            raise ValueError(f"unsupported encoding {enc}")
        recs.append((net, sta, loc, cha, t0, _rate(fac, mul), data))
        pos += reclen
    traces = []
    recs.sort(key=lambda r: (r[0], r[1], r[2], r[3], r[4]))
    for r in recs:
        if traces:
            tr = traces[-1]
            key = (tr["net"], tr["sta"], tr["loc"], tr["cha"])
            expect = tr["t0"] + len(tr["data"]) / tr["fs"]
            if key == r[:4] and abs(r[4] - expect) < 0.5 / r[5]:
                tr["data"] = np.concatenate([tr["data"], r[6]])
                continue
        traces.append({"net": r[0], "sta": r[1], "loc": r[2], "cha": r[3], "t0": r[4], "fs": r[5], "data": r[6]})
    return traces
