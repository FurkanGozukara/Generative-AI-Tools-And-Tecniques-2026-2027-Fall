@echo off
rem Two-pass loudness normalization with FFmpeg (Lecture 12). Usage: loudnorm_2pass.bat input.mp4 output.mp4
rem Uses the Python of the ComfyUI install next to this course folder; change the path if yours differs.
"%~dp0..\..\ComfyUI_Week01\venv\Scripts\python.exe" "%~dp0loudnorm_2pass.py" %1 %2 --I -14 --TP -1 --ar 48000 --bitrate 320k
