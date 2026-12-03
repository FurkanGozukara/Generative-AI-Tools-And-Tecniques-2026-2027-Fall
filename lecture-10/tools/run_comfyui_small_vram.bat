@echo off
title ComfyUI
rem Lecture 10: the same ComfyUI, told to keep 24 GB of a 32 GB card free, so it behaves like a card with about 8 GB.
rem Change the folder below if your ComfyUI is elsewhere, and 24 to match your own card.
cd /d "%~dp0..\..\ComfyUI_Week01"
venv\Scripts\python.exe main.py --enable-manager --port 8189 --reserve-vram 24
pause
