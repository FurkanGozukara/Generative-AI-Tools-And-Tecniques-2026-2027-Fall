"""Lecture 12 course helper: bring a video's sound to a loudness target and a true-peak limit with FFmpeg.

Pass 1 measures the file with FFmpeg's loudnorm filter (integrated loudness, true peak, loudness range). Pass 2 raises or
lowers the whole mix by one gain, the difference to the target, and a peak limiter, run at four times the sample rate,
keeps the true peak under the limit. Limiting takes back a little loudness, so the helper measures the result and corrects
the gain, at most four times. The picture is copied unchanged.

  python loudnorm_2pass.py <input.mp4> <output.mp4> [--I -14] [--TP -1] [--ar 48000] [--bitrate 320k]
"""
import argparse
import json
import re
import subprocess
import sys


def measure(path, I, TP):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", f"loudnorm=I={I}:TP={TP}:print_format=json", "-f", "null", "-"]
    err = subprocess.run(cmd, capture_output=True, text=True).stderr
    block = re.findall(r"\{[^{}]*\}", err)
    if not block:
        sys.exit("FFmpeg printed no loudnorm measurement:\n" + err[-2000:])
    m = json.loads(block[-1])
    return float(m["input_i"]), float(m["input_tp"]), float(m["input_lra"])


def render(src, dst, gain, limit_db, ar, bitrate):
    limit = 10 ** (limit_db / 20)
    filt = (f"aresample=192000,volume={gain:.2f}dB,alimiter=limit={limit:.4f}:attack=1:release=50:level=false,"
            f"aresample={ar}")
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-y", "-i", src, "-c:v", "copy", "-af", filt, "-ar", str(ar),
           "-c:a", "aac", "-b:a", bitrate, dst]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(r.stderr[-2000:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--I", type=float, default=-14.0)
    ap.add_argument("--TP", type=float, default=-1.0)
    ap.add_argument("--ar", type=int, default=48000)
    ap.add_argument("--bitrate", default="320k")
    a = ap.parse_args()

    i0, tp0, lra0 = measure(a.input, a.I, a.TP)
    print("Pass 1, measured input:")
    print(f"  Integrated loudness: {i0:.1f} LUFS")
    print(f"  True peak:           {tp0:.1f} dBTP")
    print(f"  Loudness range:      {lra0:.1f} LU")
    gain = a.I - i0
    limit_db = a.TP - 0.5  # half a decibel of room for the AAC encoder
    print(f"Pass 2, one gain of {gain:+.1f} dB for the whole mix, true peak limited to {a.TP:.1f} dBTP:")
    for k in range(1, 5):
        render(a.input, a.output, gain, limit_db, a.ar, a.bitrate)
        i1, tp1, _lra = measure(a.output, a.I, a.TP)
        if (abs(i1 - a.I) <= 0.2 and tp1 <= a.TP) or k == 4:
            break
        gain += a.I - i1
        if tp1 > a.TP:
            limit_db -= tp1 - a.TP + 0.1
    print(f"  Final gain {gain:+.1f} dB after {k} measurement(s)")
    print("Delivered file, measured again:")
    print(f"  Integrated loudness: {i1:.1f} LUFS (target {a.I:.1f})")
    print(f"  True peak:           {tp1:.1f} dBTP (limit {a.TP:.1f})")
    print(f"  Saved: {a.output}, {a.ar} Hz")


if __name__ == "__main__":
    main()
