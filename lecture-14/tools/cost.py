"""Lecture 14 course helper: cost per accepted result for two local recipes.

  python cost.py cost_settings.json

Reads three things and writes evaluation/cost.csv:
  - measured: the VRAM monitor's benchmark_log.csv (Lecture 10 helper): the shared start-up run that loaded the
    models ("startup"), and for each recipe every run of its batch as run:images, retries and failed runs included;
  - counted: accepted.csv from the blind comparison (blind.py reveal);
  - assumed: the electricity price, the power you assume the computer draws and the hardware share per hour.
Measured values and assumptions stay in separate columns. A recipe with no accepted attempt reports
"no usable result" instead of a cost per accepted image.
"""
import csv
import json
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sp = Path(sys.argv[1]).resolve()
    s = json.loads(sp.read_text(encoding="utf-8"))
    base = sp.parent
    bench = {int(r["run"]): r for r in csv.DictReader(open(base / s["benchmark_csv"], encoding="utf-8"))}
    accepted = {r["recipe"]: r for r in csv.DictReader(open(base / s["accepted_csv"], encoding="utf-8"))}
    a = s["assumptions"]
    money = a["price_per_kwh"]
    hardware_per_hour = a["hardware_price"] / (a["amortisation_years"] * 365 * a["use_hours_per_day"])
    def row(item):
        run, images = (int(x) for x in str(item).split(":"))
        if run not in bench:
            sys.exit(f"Run {run} is not in {s['benchmark_csv']}: read the run numbers from the monitor.")
        r = bench[run]
        return run, images, float(r["seconds"]), int(r["peak_vram_mb"]), r["outcome"]

    cur = a["currency"]
    rows = []
    print("Measured, counted and assumed values per recipe\n")
    startup = s.get("startup")
    if startup:
        run, _, sec, vram, _ = row(f"{startup['run']}:0")
        print(f"Start-up, shared by both recipes: run {run} ({startup['what']}) took {sec:.1f} s with the models "
              f"loading from disk; peak VRAM {vram:,} MB. Both recipes then used the loaded models.\n")
    for recipe, spec in s["recipes"].items():
        runs = [row(item) for item in spec["runs"]]
        failed = sum(1 for r in runs if r[4] != "success")
        wall = sum(r[2] for r in runs)  # every run of the batch, retries and failed runs included
        made = sum(r[1] for r in runs)
        rated = accepted.get(recipe)
        n_rated = int(rated["attempts"]) if rated else made
        n_ok = int(rated["accepted"]) if rated else 0
        hours = wall / 3600
        energy_wh = a["system_power_watts"] * hours
        cost = energy_wh / 1000 * money + hardware_per_hour * hours
        per_ok = f"{cost / n_ok:.4f}" if n_ok else "no usable result"
        per_ok_s = f"{wall / n_ok:.1f}" if n_ok else "no usable result"
        rows.append({
            "recipe": recipe, "model": spec["model"], "runs": " ".join(str(r[0]) for r in runs),
            "seconds": f"{wall:.1f}", "images_made": made, "seconds_per_image": f"{wall / made:.2f}",
            "peak_vram_mb": max(r[3] for r in runs), "failed_runs": failed,
            "attempts_rated": n_rated, "accepted": n_ok, "seconds_per_accepted": per_ok_s,
            "assumed_energy_wh": f"{energy_wh:.1f}", f"assumed_cost_{cur}": f"{cost:.4f}",
            f"cost_per_accepted_{cur}": per_ok,
        })
        print(f"{recipe} ({spec['model']})")
        print(f"  measured  {wall:.1f} s for {made} images in run{'s' if len(runs) > 1 else ''} "
              f"{', '.join(str(r[0]) for r in runs)} ({wall / made:.2f} s per image); "
              f"peak VRAM {max(r[3] for r in runs):,} MB; failed runs {failed}")
        print(f"  counted   {n_ok} of {n_rated} accepted on the blind criterion")
        print(f"  assumed   {energy_wh:.1f} Wh at {a['system_power_watts']} W plus the hardware share "
              f"({hardware_per_hour:.2f} {cur} per hour of use): {cost:.4f} {cur}")
        print(f"  result    {per_ok_s if n_ok else 'no usable result'}"
              + (f" s and {per_ok} {cur} per accepted image" if n_ok else " (nothing to divide by)") + "\n")
    out = (base / s["output_csv"]).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("Assumptions: " + "; ".join(f"{k} = {v}" for k, v in a.items()))
    print(f"Saved: {out}")


if __name__ == "__main__":
    main()
