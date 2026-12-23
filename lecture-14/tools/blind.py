"""Lecture 14 course helper: a blind comparison of two recipes on one stated criterion.

  python blind.py make blind_settings.json
      Collects the attempts of both recipes, shuffles them with a fixed seed and saves them as numbered copies
      (evaluation/blind/attempts/01.png ...) next to reference.png, one overview sheet (sheet.png), an empty
      ratings.txt and the key in evaluation/blind/key/key.json. Look at every numbered image at full size, then
      rate. Do not open the key before you have rated every number.

  python blind.py reveal blind_settings.json [--second ratings_2.txt]
      Reads the numbers you accepted in ratings.txt, opens the key and prints, per recipe, accepted / attempts with
      a 95 % Wilson interval. With a second rating file (another person, or you again on a reshuffled sheet) it also
      prints the agreement between the two ratings and Cohen's kappa. Writes evaluation/blind/accepted.csv.

The experimental unit here is one generated attempt (prompt + seed), judged by one person: more numbers from the same
person do not add independent raters, and twelve attempts per recipe can only show a large difference.
"""
import argparse
import csv
import json
import math
import random
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def font(size):
    for name in ("arialbd.ttf", "arial.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def scene_of(name):
    m = re.search(r"scene_(\d+)", name)
    return m.group(1) if m else "?"


def attempts(s, base):
    folder = (base / s["image_folder"]).resolve()
    rows = []
    for recipe, names in s["recipes"].items():
        for name in names:
            if not (folder / name).is_file():
                sys.exit(f"Missing {folder / name}: check image_folder and the file names in the settings.")
            rows.append({"recipe": recipe, "file": name, "scene": scene_of(name)})
    return folder, rows


def make(s, out, base):
    folder, rows = attempts(s, base)
    rng = random.Random(s["shuffle_seed"])
    scenes = sorted({r["scene"] for r in rows})
    ordered = []
    for sc in scenes:  # blocked by scene: each scene's attempts from both recipes are shuffled together
        block = [r for r in rows if r["scene"] == sc]
        rng.shuffle(block)
        ordered += block
    for i, r in enumerate(ordered, 1):
        r["number"] = i
    tw = 420
    th = round(tw * 768 / 1344)
    cols = max(sum(r["scene"] == sc for r in ordered) for sc in scenes)
    ref = Image.open((base / s["reference"]).resolve()).convert("RGB")
    rw = round(ref.width * (th * 2) / ref.height)
    band = th + 70
    head = 120
    sheet = Image.new("RGB", (rw + 60 + cols * (tw + 12), head + len(scenes) * band + 20), "white")
    d = ImageDraw.Draw(sheet)
    d.text((20, 20), s["criterion"], fill="black", font=font(28))
    d.text((20, 66), "Reference (not part of the test)", fill="#444444", font=font(22))
    sheet.paste(ref.resize((rw, th * 2)), (20, head))
    x0 = rw + 60
    for k, sc in enumerate(scenes):
        y = head + k * band
        d.text((x0, y), f"Scene {sc}: {s.get('scenes', {}).get(sc, '')}", fill="black", font=font(24))
        for c, r in enumerate([r for r in ordered if r["scene"] == sc]):
            x = x0 + c * (tw + 12)
            sheet.paste(Image.open(folder / r["file"]).convert("RGB").resize((tw, th)), (x, y + 40))
            d.rectangle([x, y + 40, x + 58, y + 80], fill="black")
            d.text((x + 8, y + 42), str(r["number"]), fill="white", font=font(30))
    out.mkdir(parents=True, exist_ok=True)
    (out / "key").mkdir(exist_ok=True)
    (out / "attempts").mkdir(exist_ok=True)
    for r in ordered:
        Image.open(folder / r["file"]).save(out / "attempts" / f"{r['number']:02d}_scene{r['scene']}.png")
    ref.save(out / "reference.png")
    sheet.save(out / "sheet.png")
    (out / "key" / "key.json").write_text(json.dumps(ordered, indent=1), encoding="utf-8")
    ratings = out / "ratings.txt"
    if not ratings.exists():
        brief = "".join(f"# Scene {sc}: {s.get('scenes', {}).get(sc, '')}\n" for sc in scenes)
        ratings.write_text(f"# {s['criterion']}\n{brief}# Write the numbers you accept after the colon, "
                           "separated by spaces.\naccepted:\n", encoding="utf-8")
    print(f"{len(ordered)} attempts, shuffled within each scene (seed {s['shuffle_seed']}): {out / 'attempts'}, "
          f"overview {out / 'sheet.png'}\n"
          f"Rate them in {ratings}; the key stays in {out / 'key'} until you reveal.")


def accepted_numbers(path, total):
    lines = [l for l in Path(path).read_text(encoding="utf-8").splitlines() if not l.lstrip().startswith("#")]
    text = "\n".join(lines)
    if "accepted:" not in text.lower():
        sys.exit(f"{path} has no 'accepted:' line.")
    nums = {int(n) for n in re.findall(r"\d+", text[text.lower().index("accepted:"):])}
    bad = sorted(n for n in nums if not 1 <= n <= total)
    if bad:
        sys.exit(f"{path}: numbers outside 1-{total}: {bad}")
    return nums


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centre - half), min(1.0, centre + half)


def reveal(s, out, second):
    rows = json.loads((out / "key" / "key.json").read_text(encoding="utf-8"))
    acc = accepted_numbers(out / "ratings.txt", len(rows))
    lines = [["recipe", "attempts", "accepted", "rate", "ci95_low", "ci95_high"]]
    print(f"Criterion: {s['criterion']}")
    for recipe in s["recipes"]:
        mine = [r for r in rows if r["recipe"] == recipe]
        k = sum(r["number"] in acc for r in mine)
        lo, hi = wilson(k, len(mine))
        print(f"  {recipe}: {k} of {len(mine)} accepted ({k / len(mine):.0%}, 95 % interval {lo:.0%} to {hi:.0%})"
              f"   numbers {sorted(r['number'] for r in mine)}")
        scenes = sorted({re.search(r"scene_(\d+)", r["file"]).group(1) for r in mine})
        print("      per scene: " + ", ".join(
            f"scene {sc} {sum(r['number'] in acc for r in mine if f'scene_{sc}_' in r['file'])} of "
            f"{sum(f'scene_{sc}_' in r['file'] for r in mine)}" for sc in scenes))
        lines.append([recipe, len(mine), k, f"{k / len(mine):.3f}", f"{lo:.3f}", f"{hi:.3f}"])
    print("  The four attempts of one scene share its prompt, so they are not fully independent: treat these intervals as\n"
          "  optimistic, and repeat the test with more prompts or a second rater before a broader claim.")
    with open(out / "accepted.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(lines)
    if second:
        other = accepted_numbers(second, len(rows))
        same = sum((r["number"] in acc) == (r["number"] in other) for r in rows)
        n = len(rows)
        p1, p2 = len(acc) / n, len(other) / n
        pe = p1 * p2 + (1 - p1) * (1 - p2)
        po = same / n
        kappa = (po - pe) / (1 - pe) if pe < 1 else 1.0
        print(f"  Agreement with {Path(second).name}: {same} of {n} ({po:.0%}), Cohen's kappa {kappa:.2f}")
    print(f"Saved: {out / 'accepted.csv'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["make", "reveal"])
    ap.add_argument("settings")
    ap.add_argument("--second")
    a = ap.parse_args()
    sp = Path(a.settings).resolve()
    s = json.loads(sp.read_text(encoding="utf-8"))
    out = (sp.parent / s["output_folder"]).resolve()
    make(s, out, sp.parent) if a.step == "make" else reveal(s, out, a.second)


if __name__ == "__main__":
    main()
