@echo off
title VRAM monitor
rem Uses the Python of the ComfyUI install next to this course folder and the address our launcher uses (port 8189);
rem change both if yours differ (the usual ComfyUI address is http://127.0.0.1:8188).
"%~dp0..\..\ComfyUI_Week01\venv\Scripts\python.exe" "%~dp0vram_monitor.py" --url http://127.0.0.1:8189
pause
