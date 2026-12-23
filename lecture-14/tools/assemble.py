"""Lecture 14 course helper: assemble the three-shot clip from its saved stages.

Reads one settings file (dawn_settings.json) and, with FFmpeg:
  1. joins the three shots in order (picture re-encoded once, H.264, 24 fps);
  2. keeps each shot's own generated sound as the effects track;
  3. places each narration line a fixed time after its shot starts;
  4. lays the music bed under the whole clip with a fade at the end;
  5. mixes the three tracks, then brings the mix to the loudness target in two passes (Lecture 12 helper);
  6. writes the captions (SRT) from the line placements and burns a captioned copy.
Every stage file is only read; the results go to the output folder named in the settings, and the separate tracks
(dialogue, music, effects) are saved beside the final file.

  python assemble.py dawn_settings.json
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import loudnorm_2pass  # noqa: E402  (the Lecture 12 helper, copied beside this file)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("FFmpeg failed:\n" + " ".join(cmd) + "\n" + r.stderr[-1500:])
    return r


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]).stdout
    return float(out.strip())


def stamp(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    settings_path = Path(sys.argv[1]).resolve()
    s = json.loads(settings_path.read_text(encoding="utf-8"))
    # relative folders are read from the settings file's own folder
    src = (settings_path.parent / s["stage_folder"]).resolve()
    out = (settings_path.parent / s["output_folder"]).resolve()
    missing = [p for p in [*s["shots"], *s["voice"], s["music"]] if not (src / p).is_file()]
    if missing:
        sys.exit(f"Missing stage files in {src}:\n  " + "\n  ".join(missing) +
                 "\nCheck stage_folder in the settings file, or run the stage that makes the file.")
    out.mkdir(parents=True, exist_ok=True)
    name = s["name"]
    shots = [src / p for p in s["shots"]]
    lengths = [duration(p) for p in shots]
    starts = [sum(lengths[:i]) for i in range(len(shots))]
    total = sum(lengths)

    # 1 + 2: picture and the shots' own sound, joined in order
    inputs = sum((["-i", str(p)] for p in shots), [])
    chain = "".join(f"[{i}:v][{i}:a]" for i in range(len(shots))) + f"concat=n={len(shots)}:v=1:a=1[v][a]"
    picture = out / f"{name}_picture.mp4"
    effects = out / f"{name}_effects.wav"
    run(["ffmpeg", "-hide_banner", "-y", *inputs, "-filter_complex", chain, "-map", "[v]", "-c:v", "libx264", "-crf", "16",
         "-preset", "slow", "-pix_fmt", "yuv420p", "-r", "24", "-an", str(picture),
         "-map", "[a]", "-ar", "48000", "-ac", "2", str(effects)])

    # 3: narration lines, each placed line_start seconds after its shot begins
    places = [starts[i] + s["line_start"] for i in range(len(shots))]
    voice_in = sum((["-i", str(src / p)] for p in s["voice"]), [])
    delays = "".join(f"[{i}:a]aresample=48000,pan=stereo|c0=c0|c1=c0,adelay={int(places[i] * 1000)}:all=1[l{i}];"
                     for i in range(len(s["voice"])))
    dialogue = out / f"{name}_dialogue.wav"
    run(["ffmpeg", "-hide_banner", "-y", *voice_in, "-filter_complex",
         delays + "".join(f"[l{i}]" for i in range(len(s["voice"]))) +
         f"amix=inputs={len(s['voice'])}:normalize=0,apad,atrim=0:{total:.3f}[d]", "-map", "[d]", str(dialogue)])

    # 4: the music bed, trimmed to the clip and faded out over the last second
    music = out / f"{name}_music.wav"
    run(["ffmpeg", "-hide_banner", "-y", "-i", str(src / s["music"]), "-af",
         f"aresample=48000,apad,atrim=0:{total:.3f},afade=t=out:st={total - 1:.3f}:d=1", "-ac", "2", str(music)])

    # 5: mix (dialogue on top), then two-pass loudness on the muxed file
    mixed = out / f"{name}_mixed.mp4"
    run(["ffmpeg", "-hide_banner", "-y", "-i", str(picture), "-i", str(dialogue), "-i", str(music), "-i", str(effects),
         "-filter_complex",
         f"[1:a]volume={s['dialogue_gain_db']}dB[d];[2:a]volume={s['music_gain_db']}dB[m];"
         f"[3:a]volume={s['effects_gain_db']}dB[e];[d][m][e]amix=inputs=3:normalize=0[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "pcm_s24le", str(mixed.with_suffix(".mov"))])
    clean = out / f"{name}_clean.mp4"
    sys.argv = ["loudnorm_2pass", str(mixed.with_suffix(".mov")), str(clean), "--I", str(s["loudness_lufs"]),
                "--TP", str(s["true_peak_db"]), "--ar", "48000", "--bitrate", "320k"]
    loudnorm_2pass.main()

    # 6: captions from the placements; each ends with its line, never after its shot
    rows = []
    for i, line in enumerate(s["lines"]):
        end = min(places[i] + duration(src / s["voice"][i]) + s["caption_tail"], starts[i] + lengths[i] - 0.05)
        rows.append(f"{i + 1}\n{stamp(places[i])} --> {stamp(end)}\n{line}\n")
    # the caption file goes into captions/: a player that finds a .srt named like the clip beside it (MPC-HC, VLC) draws
    # the captions a second time over the burned ones; players look in subtitles/ and subs/, not in captions/
    srt = out / "captions" / f"{name}.srt"
    srt.parent.mkdir(exist_ok=True)
    srt.write_text("\n".join(rows), encoding="utf-8")
    final = out / f"{name}.mp4"
    style = s["caption_style"]
    # run inside the output folder: the subtitles filter reads a plain file name there (no drive-letter escaping)
    burn = subprocess.run(["ffmpeg", "-hide_banner", "-y", "-i", clean.name, "-vf",
                           f"subtitles=captions/{srt.name}:force_style='{style}'", "-c:v", "libx264", "-crf", "16", "-preset",
                           "slow", "-pix_fmt", "yuv420p", "-c:a", "copy", final.name], cwd=out, capture_output=True,
                          text=True)
    if burn.returncode != 0:
        sys.exit("FFmpeg failed while burning the captions:\n" + burn.stderr[-1500:])
    mixed.with_suffix(".mov").unlink()

    print(f"\nShots: {', '.join(f'{p.name} {d:.2f} s' for p, d in zip(shots, lengths))}  (total {total:.2f} s)")
    for i, line in enumerate(s["lines"]):
        print(f"Line {i + 1} at {places[i]:.2f} s: {line}")
    print(f"Saved: {final.name} (captioned), {clean.name} (no captions), {srt.relative_to(out)}, "
          f"{dialogue.name}, {music.name}, {effects.name}\nFolder: {out}")


if __name__ == "__main__":
    main()
