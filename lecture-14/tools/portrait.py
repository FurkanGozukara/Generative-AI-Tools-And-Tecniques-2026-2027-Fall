"""Lecture 14 course helper: make the 9:16 portrait copy of the finished 16:9 clip, two ways.

  python portrait.py dawn_settings.json

crop: cuts a 9:16 window out of every shot (its centre per shot comes from "portrait_crop_x" in the settings) and
      scales it to 720 x 1280. Nothing is added, but whatever lies outside the window is lost.
pad:  scales the whole 16:9 picture to 720 pixels wide and centres it on a black 720 x 1280 frame. Everything stays,
      but smaller, with empty bands above and below.
Both start from the clean (uncaptioned) final file and burn the same SRT again, moved for the new frame: in the crop
copy above the bottom of the picture, in the pad copy inside the lower band. The 16:9 files are only read.
"""
import json
import subprocess
import sys
from pathlib import Path


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("FFmpeg failed:\n" + r.stderr[-1500:])


def main():
    sp = Path(sys.argv[1]).resolve()
    s = json.loads(sp.read_text(encoding="utf-8"))
    out = (sp.parent / s["output_folder"]).resolve()
    name = s["name"]
    clean, srt = f"{name}_clean.mp4", f"captions/{name}.srt"   # assemble.py keeps it in captions/
    for f in (clean, srt):
        if not (out / f).is_file():
            sys.exit(f"Missing {out / f}: run assemble.bat first.")
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=width,height:format=duration", "-of", "json", str(out / clean)],
                           capture_output=True, text=True, check=True).stdout
    info = json.loads(probe)
    w, h = info["streams"][0]["width"], info["streams"][0]["height"]
    total = float(info["format"]["duration"])
    per = total / len(s["shots"])
    style = s["portrait_caption_style"]

    # crop: one window per shot, joined again
    cw = round(h * 9 / 16 / 2) * 2
    parts, labels = [], []
    for i, cx in enumerate(s["portrait_crop_x"]):
        x = min(max(cx - cw // 2, 0), w - cw)
        parts.append(f"[0:v]trim={i * per:.4f}:{(i + 1) * per:.4f},setpts=PTS-STARTPTS,crop={cw}:{h}:{x}:0,"
                     f"scale=720:1280:flags=lanczos[c{i}]")
        labels.append(f"[c{i}]")
    graph = ";".join(parts) + ";" + "".join(labels) + f"concat=n={len(labels)}:v=1:a=0,setsar=1," \
        f"subtitles={srt}:original_size=720x1280:force_style='{style},MarginV={s['portrait_margin_crop']}'[v]"
    run(["ffmpeg", "-hide_banner", "-y", "-i", clean, "-filter_complex", graph, "-map", "[v]", "-map", "0:a",
         "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "copy",
         f"{name}_portrait_crop.mp4"], out)

    # pad: the whole picture, smaller, on a 9:16 frame
    graph = f"[0:v]scale=720:-2:flags=lanczos,pad=720:1280:(ow-iw)/2:(oh-ih)/2:black,setsar=1," \
        f"subtitles={srt}:original_size=720x1280:force_style='{style},MarginV={s['portrait_margin_pad']}'[v]"
    run(["ffmpeg", "-hide_banner", "-y", "-i", clean, "-filter_complex", graph, "-map", "[v]", "-map", "0:a",
         "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "copy",
         f"{name}_portrait_pad.mp4"], out)
    print(f"Crop window {cw} x {h} per shot, centred at x = {s['portrait_crop_x']}, scaled to 720 x 1280")
    print(f"Saved: {name}_portrait_crop.mp4 and {name}_portrait_pad.mp4\nFolder: {out}")


if __name__ == "__main__":
    main()
