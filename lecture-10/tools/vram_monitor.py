"""VRAM monitor for ComfyUI runs (Generative AI course, Lecture 10).

ComfyUI prints how long each run took ("Prompt executed in ...") but not how much memory it needed at its peak.
This small helper watches your local ComfyUI server and your GPU and, for every run it sees, prints one row:

    run 3 | minimax_h3_fl2va_pruned_bf16 | seed 1002 | 61.2 s | peak VRAM 29,812 MB (before 2,101 MB) | peak RAM 71.3 GB (before 40.2 GB)

and appends the same values to benchmark_log.csv next to this file.

How it measures:
- VRAM: `nvidia-smi` reports the memory in use on the whole GPU four times a second. The peak is the highest of those
  readings while a run is in the queue. It includes other programs on the same GPU (the "before" value shows what was
  in use just before the run), and a spike shorter than a quarter second can be missed.
- RAM: the memory in use on the whole computer, read the same way.
- Time: ComfyUI's own start and end timestamps of the run, read from its history.
- Model and seed: read from the run's own workflow in ComfyUI's history (every Load Diffusion Model file and the first
  seed value it finds).

Requirements: an NVIDIA GPU with its driver (nvidia-smi comes with it) and any Python 3.10 or newer. It uses only the
Python standard library, so ComfyUI's own Python works. Close it with Ctrl+C.

Usage: python vram_monitor.py [--url http://127.0.0.1:8188] [--gpu 0] [--csv benchmark_log.csv]
Without --url it looks for ComfyUI on ports 8188 and 8189.
"""
import argparse
import csv
import ctypes
import json
import os
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime

POLL_SECONDS = 0.25


class MemoryStatus(ctypes.Structure):
    _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong),
                ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong),
                ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong),
                ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong),
                ('ullAvailExtendedVirtual', ctypes.c_ulonglong)]


def ram_used_total_gb():
    """System RAM in use and total, in GB (Windows; elsewhere from /proc/meminfo)."""
    if os.name == 'nt':
        status = MemoryStatus()
        status.dwLength = ctypes.sizeof(MemoryStatus)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
        total = status.ullTotalPhys
        return (total - status.ullAvailPhys) / 1e9, total / 1e9
    info = {}
    with open('/proc/meminfo', encoding='utf-8') as f:
        for line in f:
            key, value = line.split(':', 1)
            info[key] = int(value.split()[0]) * 1024
    return (info['MemTotal'] - info['MemAvailable']) / 1e9, info['MemTotal'] / 1e9


class GpuSampler(threading.Thread):
    """Reads nvidia-smi's streaming output: one line per quarter second."""

    def __init__(self, gpu):
        super().__init__(daemon=True)
        self.gpu = gpu
        self.used_mb = None
        self.total_mb = None
        self.name = None
        self.error = None
        self.lock = threading.Lock()
        self.window_peak = None

    def run(self):
        command = ['nvidia-smi', f'--id={self.gpu}', '--query-gpu=memory.used,memory.total,name',
                   '--format=csv,noheader,nounits', f'-lms={int(POLL_SECONDS * 1000)}']
        flags = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
        try:
            process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
                                       creationflags=flags)
        except OSError as exc:
            self.error = f'nvidia-smi could not start: {exc}'
            return
        for line in process.stdout:
            parts = [p.strip() for p in line.split(',')]
            if len(parts) < 3:
                continue
            try:
                used, total = int(float(parts[0])), int(float(parts[1]))
            except ValueError:
                continue
            with self.lock:
                self.used_mb, self.total_mb, self.name = used, total, parts[2]
                if self.window_peak is not None:
                    self.window_peak = max(self.window_peak, used)

    def start_window(self):
        with self.lock:
            self.window_peak = self.used_mb or 0

    def end_window(self):
        with self.lock:
            peak, self.window_peak = self.window_peak, None
        return peak


def get_json(url, timeout=2.0):
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return json.loads(response.read().decode('utf-8'))


def find_server(candidates):
    for url in candidates:
        try:
            get_json(url.rstrip('/') + '/queue', timeout=1.0)
            return url.rstrip('/')
        except (urllib.error.URLError, OSError, ValueError):
            continue
    return None


def running_ids(queue):
    """Prompt ids ComfyUI is executing now (queue_running rows are [number, prompt_id, prompt, ...])."""
    return [row[1] for row in queue.get('queue_running', []) if isinstance(row, list) and len(row) > 1]


def describe_run(entry):
    """Model files, first seed and execution seconds from one /history entry."""
    prompt = entry.get('prompt', [])
    graph = prompt[2] if isinstance(prompt, list) and len(prompt) > 2 and isinstance(prompt[2], dict) else {}
    models, seed = [], None
    for node in graph.values():
        if not isinstance(node, dict):
            continue
        inputs = node.get('inputs', {})
        if node.get('class_type') in ('UNETLoader', 'CheckpointLoaderSimple', 'WanVideoModelLoader'):
            name = inputs.get('unet_name') or inputs.get('ckpt_name') or inputs.get('model')
            if isinstance(name, str):
                models.append(os.path.splitext(os.path.basename(name.replace('\\', '/')))[0])
        if seed is None:
            for key in ('noise_seed', 'seed'):
                value = inputs.get(key)
                if isinstance(value, int):
                    seed = value
                    break
    seconds = None
    status = entry.get('status', {})
    stamps = {m[0]: m[1].get('timestamp') for m in status.get('messages', [])
              if isinstance(m, list) and len(m) > 1 and isinstance(m[1], dict)}
    start = stamps.get('execution_start')
    end = stamps.get('execution_success') or stamps.get('execution_error') or stamps.get('execution_interrupted')
    if isinstance(start, (int, float)) and isinstance(end, (int, float)):
        seconds = (end - start) / 1000.0
    outcome = status.get('status_str', 'unknown')
    return {'models': ' + '.join(dict.fromkeys(models)) or '(no diffusion model)', 'seed': seed,
            'seconds': seconds, 'outcome': outcome}


def format_row(number, info, peak_mb, idle_mb, peak_ram, idle_ram):
    seconds = f"{info['seconds']:.1f} s" if info['seconds'] is not None else 'time ?'
    seed = f"seed {info['seed']}" if info['seed'] is not None else 'no seed'
    extra = '' if info['outcome'] in ('success', 'unknown') else f" | {info['outcome']}"
    return (f"run {number} | {info['models']} | {seed} | {seconds} | peak VRAM {peak_mb:,} MB (before {idle_mb:,} MB)"
            f" | peak RAM {peak_ram:.1f} GB (before {idle_ram:.1f} GB){extra}")


def append_csv(path, row):
    new = not os.path.exists(path)
    with open(path, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if new:
            writer.writerow(['time', 'run', 'models', 'seed', 'seconds', 'peak_vram_mb', 'before_vram_mb',
                             'peak_ram_gb', 'before_ram_gb', 'outcome'])
        writer.writerow(row)


def main(argv=None):
    parser = argparse.ArgumentParser(description='Log peak VRAM, RAM and time of every ComfyUI run.')
    parser.add_argument('--url', help='ComfyUI address (default: look on ports 8188 and 8189)')
    parser.add_argument('--gpu', type=int, default=0, help='GPU index as nvidia-smi numbers it (default 0)')
    parser.add_argument('--csv', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'benchmark_log.csv'))
    args = parser.parse_args(argv)
    if os.name == 'nt':
        os.system('')  # lets the console understand the line-update codes below
    sampler = GpuSampler(args.gpu)
    sampler.start()
    candidates = [args.url] if args.url else ['http://127.0.0.1:8188', 'http://127.0.0.1:8189']
    for _ in range(40):
        if sampler.used_mb is not None or sampler.error:
            break
        time.sleep(0.1)
    if sampler.error:
        print(sampler.error)
        return 1
    ram_used, ram_total = ram_used_total_gb()
    print(f'GPU {args.gpu}: {sampler.name}, {sampler.total_mb:,} MB VRAM | RAM {ram_total:.0f} GB')
    print(f'Log file: {args.csv}')
    server, current, number = None, None, 0
    idle_mb, idle_ram, peak_ram = 0, ram_used, ram_used
    while True:
        if server is None:
            server = find_server(candidates)
            if server is None:
                sys.stdout.write('\r\x1b[2KWaiting for ComfyUI ...')
                sys.stdout.flush()
                time.sleep(1.0)
                continue
            sys.stdout.write(f'\r\x1b[2KWatching ComfyUI at {server}\n')
        try:
            ids = running_ids(get_json(server + '/queue'))
        except (urllib.error.URLError, OSError, ValueError):
            server = None
            continue
        ram_used, _ = ram_used_total_gb()
        if current is None and ids:
            current = ids[0]
            idle_mb, idle_ram, peak_ram = sampler.used_mb or 0, ram_used, ram_used
            sampler.start_window()
        elif current is not None:
            peak_ram = max(peak_ram, ram_used)
            if current not in ids:
                peak_mb = sampler.end_window() or 0
                info = None
                for _ in range(20):
                    try:
                        history = get_json(f'{server}/history/{current}')
                    except (urllib.error.URLError, OSError, ValueError):
                        history = {}
                    if current in history:
                        info = describe_run(history[current])
                        break
                    time.sleep(0.1)
                info = info or {'models': '(history not found)', 'seed': None, 'seconds': None, 'outcome': 'unknown'}
                number += 1
                sys.stdout.write('\r\x1b[2K' + format_row(number, info, peak_mb, idle_mb, peak_ram, idle_ram) + '\n')
                append_csv(args.csv, [datetime.now().isoformat(timespec='seconds'), number, info['models'],
                                      info['seed'], None if info['seconds'] is None else round(info['seconds'], 2),
                                      peak_mb, idle_mb, round(peak_ram, 2), round(idle_ram, 2), info['outcome']])
                current = None
                if ids:
                    current = ids[0]
                    idle_mb, idle_ram, peak_ram = sampler.used_mb or 0, ram_used, ram_used
                    sampler.start_window()
        state = 'running' if current else 'idle'
        sys.stdout.write(f"\r\x1b[2K{state}: VRAM {sampler.used_mb or 0:,} MB | RAM {ram_used:.1f} GB")
        sys.stdout.flush()
        time.sleep(POLL_SECONDS)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print('\nStopped.')
