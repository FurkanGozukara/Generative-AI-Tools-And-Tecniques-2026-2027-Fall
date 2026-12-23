"""Lecture 14 course helper: inspect a clip at the frames that matter and put a number beside them.

  python frame_check.py dawn_final.mp4 --shots 3
      Takes the start, middle and end frame of every shot and the frames on both sides of every cut,
      prints SSIM (structural similarity, 1.0 = identical pixels) for each neighbouring pair, and saves
      one contact sheet (<clip>_frames.png) so you can look at the same frames yourself.

  python frame_check.py source.mp4 repaired.mp4
      Compares two versions of the same shot frame by frame and prints the SSIM of the start, middle
      and end frames and the average over all frames.

SSIM compares light, contrast and structure of two pictures. It does not know who is in the picture, what
the brief asked for, or whether a cut makes sense: read the number next to the frames, never instead of them.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                          "stream=nb_read_packets,r_frame_rate", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout.strip().split(",")
    num, den = out[0].split("/")
    return int(out[1]), float(num) / float(den)


def frame(path, index, folder):
    target = folder / f"{Path(path).stem}_{index:04d}.png"
    if not target.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-vf", f"select=eq(n\\,{index})", "-frames:v",
                        "1", str(target)], check=True)
    return target


def ssim(a, b):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(a), "-i", str(b), "-lavfi", "ssim", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(re.findall(r"All:([0-9.]+)", err)[-1])


def sheet(rows, target, scale=0.3):
    first = Image.open(rows[0][1][0])
    w, h = int(first.width * scale), int(first.height * scale)
    cols = max(len(r) - 1 for r in rows)
    img = Image.new("RGB", (w * cols, (h + 26) * len(rows)), "white")
    draw = ImageDraw.Draw(img)
    for r, (label, *frames) in enumerate(rows):
        for c, (path, caption) in enumerate(frames):
            img.paste(Image.open(path).convert("RGB").resize((w, h)), (c * w, r * (h + 26) + 26))
            draw.text((c * w + 6, r * (h + 26) + 6), f"{label}  {caption}", fill="black")
    img.save(target)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("clip")
    ap.add_argument("other", nargs="?")
    ap.add_argument("--shots", type=int, default=3)
    a = ap.parse_args()
    clip = Path(a.clip).resolve()
    folder = clip.parent / (clip.stem + "_frames")
    folder.mkdir(exist_ok=True)
    count, fps = probe(clip)

    if a.other:
        other = Path(a.other).resolve()
        n2, _ = probe(other)
        n = min(count, n2)
        err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(clip), "-i", str(other), "-lavfi", "ssim", "-frames:v",
                              str(n), "-f", "null", "-"], capture_output=True, text=True).stderr
        print(f"{clip.name} against {other.name}, {n} frames")
        rows = []
        for label, i in (("start", 0), ("middle", n // 2), ("end", n - 1)):
            fa, fb = frame(clip, i, folder), frame(other, i, folder)
            print(f"  {label:6s} frame {i:4d} ({i / fps:5.2f} s): SSIM {ssim(fa, fb):.3f}")
            rows.append((label, (fa, clip.name), (fb, other.name)))
        print(f"  average over all frames: SSIM {float(re.findall(r'All:([0-9.]+)', err)[-1]):.3f}")
        sheet(rows, clip.parent / f"{clip.stem}_vs_{other.stem}.png", 0.45)
        print(f"Contact sheet: {clip.stem}_vs_{other.stem}.png")
        return

    per = count // a.shots
    rows, pairs = [], []
    for s in range(a.shots):
        first, last = s * per, (s + 1) * per - 1 if s < a.shots - 1 else count - 1
        picks = [("start", first), ("middle", (first + last) // 2), ("end", last)]
        files = [(frame(clip, i, folder), f"{name} {i / fps:.2f} s") for name, i in picks]
        rows.append((f"shot {s + 1}", *files))
        pairs += [(f"shot {s + 1} start -> middle", files[0][0], files[1][0]),
                  (f"shot {s + 1} middle -> end", files[1][0], files[2][0])]
        if s < a.shots - 1:
            pairs.append((f"cut {s + 1}|{s + 2} (frames {last} and {last + 1})", files[2][0], frame(clip, last + 1, folder)))
    print(f"{clip.name}: {count} frames at {fps:g} fps, {a.shots} shots of about {per} frames")
    for label, fa, fb in pairs:
        print(f"  {label:34s} SSIM {ssim(fa, fb):.3f}")
    sheet(rows, clip.parent / f"{clip.stem}_frames.png")
    print(f"Contact sheet: {clip.stem}_frames.png")


if __name__ == "__main__":
    main()
