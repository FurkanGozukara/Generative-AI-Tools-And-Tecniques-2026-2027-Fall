"""Lecture 14 course helper: write the reproducibility record of this lecture's run (REPRODUCIBILITY.md).

  python record.py record_settings.json

It reads what is already there and writes it down; it changes nothing:
  MODEL       every model file the workflows name: folder, file, size (add "hash_models": true for SHA-256, slow)
  WORKFLOW    the workflow files, and for every node pack they use: its folder, version and git commit
  PARAMS      seeds, steps, CFG, sampler, scheduler, shift, resolution and frame counts from the API workflows
  SOFTWARE    ComfyUI, frontend, templates, Python, PyTorch and CUDA, and the launch flags (from the running server)
  HARDWARE    GPU, VRAM and driver
  ENVIRONMENT the newest ComfyUI-Manager snapshot (save one from the Manager first)
  DATA        nothing was trained in this lecture
  MEASURE     the VRAM monitor's rows (time, peak VRAM, outcome)
A record documents the environment and the observed result. It does not promise identical pixels on other hardware.
"""
import csv
import hashlib
import json
import subprocess
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

PARAMS = ("seed", "noise_seed", "steps", "cfg", "sampler_name", "scheduler", "shift", "width", "height", "length",
          "batch_size", "frame_idx", "expand", "strength", "sampling_mode", "temperature", "exaggeration", "cfg_weight")


def get(url):
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 24), b""):
            h.update(block)
    return h.hexdigest()


def pack_of(module, root):
    if not module.startswith("custom_nodes."):
        return None
    folder = root / "custom_nodes" / module.split(".")[1]
    version = ""
    toml = folder / "pyproject.toml"
    if toml.exists():
        for line in toml.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.strip().startswith("version"):
                version = line.split("=", 1)[1].strip().strip('"')
                break
    rev = subprocess.run(["git", "-C", str(folder), "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
    return folder.name, version, rev.stdout.strip() if rev.returncode == 0 else ""


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sp = Path(sys.argv[1]).resolve()
    s = json.loads(sp.read_text(encoding="utf-8"))
    base = sp.parent
    url = s["comfyui_url"].rstrip("/")
    root = (base / s["comfyui_root"]).resolve()
    stats = get(url + "/system_stats")
    info = get(url + "/object_info")
    system, dev = stats["system"], stats["devices"][0]
    api_dir = (base / s["api_workflows"]).resolve()
    ui_dir = (base / s["workflows"]).resolve()
    out = []
    w = out.append
    w(f"# Reproducibility record\n\nWritten {datetime.now():%Y-%m-%d %H:%M} by record.py from the running server "
      f"{url} and the files below.\n")

    models, packs, params = {}, {}, []
    folders = {}
    for api in sorted(api_dir.glob("*.api.json")):
        prompt = json.loads(api.read_text(encoding="utf-8"))
        for node_id, spec in sorted(prompt.items(), key=lambda x: int(x[0])):
            kind = spec["class_type"]
            module = info.get(kind, {}).get("python_module", "")
            p = pack_of(module, root)
            if p:
                packs.setdefault(p, set()).add(kind)
            for key, value in spec["inputs"].items():
                if isinstance(value, str) and value.endswith((".safetensors", ".ckpt", ".pt", ".gguf", ".bin")):
                    models.setdefault(value, set()).add(api.name.replace(".api.json", ""))
                if key in PARAMS and not isinstance(value, list):
                    params.append((api.name.replace(".api.json", ""), node_id, kind, key, value))
    for folder in s["model_folders"]:
        for name in get(f"{url}/models/{folder}"):
            folders.setdefault(name, folder)

    w("## MODEL\n\n| file | folder | size | used by |" + (" SHA-256 |" if s.get("hash_models") else "") + "\n|---|---|---|---|"
      + ("---|" if s.get("hash_models") else ""))
    for name, users in sorted(models.items()):
        folder = folders.get(name, "?")
        path = next((p for p in ((base / d).resolve() / folder / name for d in s["model_roots"]) if p.exists()), None)
        size = f"{path.stat().st_size / 1e9:.2f} GB" if path else "not found"
        row = f"| {name} | {folder} | {size} | {', '.join(sorted(users))} |"
        if s.get("hash_models"):
            row += f" {sha256(path) if path else ''} |"
        w(row)
    w("\nSources and download links: MODELS.md.\n")

    w("## WORKFLOW\n\n" + "\n".join(f"- `{p.name}`" for p in sorted(ui_dir.glob("*.json"))) + "\n")
    w("| node pack | version | git commit | nodes used |\n|---|---|---|---|")
    w(f"| comfy-core (ComfyUI) | {system['comfyui_version']} | | all other nodes |")
    for (folder, version, rev), kinds in sorted(packs.items()):
        w(f"| {folder} | {version} | {rev} | {', '.join(sorted(kinds))} |")

    w("\n## PARAMS\n\n| workflow | node | type | setting | value |\n|---|---|---|---|---|")
    for wf, node_id, kind, key, value in params:
        w(f"| {wf} | {node_id} | {kind} | {key} | {value} |")

    pkgs = {p["name"]: p["installed"] for p in system.get("comfy_package_versions", [])}
    w(f"\n## SOFTWARE\n\n- ComfyUI {system['comfyui_version']}, frontend {pkgs.get('comfyui-frontend-package', '?')}, "
      f"templates {system.get('installed_templates_version', '?')}\n- Python {system['python_version'].split()[0]}, "
      f"PyTorch {system['pytorch_version']}\n- Launch flags: `{' '.join(system['argv'][1:])}`"
      f" (no attention flag: PyTorch's built-in attention)\n")
    drv = subprocess.run(["nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader"], capture_output=True,
                         text=True).stdout.strip().splitlines()
    w(f"## HARDWARE\n\n- {dev['name'].split(':')[1].strip() if ':' in dev['name'] else dev['name']}, "
      f"{dev['vram_total'] / 2**30:.1f} GB VRAM, driver {drv[0] if drv else '?'}\n"
      f"- {system['ram_total'] / 2**30:.0f} GB system RAM, {system['os']}\n")
    snaps = sorted((root / "user" / "__manager" / "snapshots").glob("*.json"), key=lambda p: p.stat().st_mtime)
    w("## ENVIRONMENT\n\n" + (f"- ComfyUI-Manager snapshot: `{snaps[-1]}`\n" if snaps else
                              "- No Manager snapshot found: save one in the Manager, then run record.py again.\n"))
    w("## DATA\n\n- Nothing was trained in this lecture; inputs are the brief, the anchor prompt and the Lecture 12 voice "
      "sample (your own recording).\n")
    w("## MEASURE\n\n| run | models | seed | seconds | peak VRAM MB | outcome |\n|---|---|---|---|---|---|")
    bench = base / s["benchmark_csv"]
    if bench.exists():
        for r in csv.DictReader(open(bench, encoding="utf-8")):
            w(f"| {r['run']} | {r['models']} | {r['seed']} | {r['seconds']} | {r['peak_vram_mb']} | {r['outcome']} |")
    target = (base / s["output"]).resolve()
    target.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{len(models)} model files, {len(packs)} node packs, {len(params)} settings. Saved: {target}")


if __name__ == "__main__":
    main()
