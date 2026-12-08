@echo off
rem Word timings to readable phrase captions (Lecture 12). Usage: words_to_srt.bat words.json corrected.txt captions.srt
rem Uses the Python of the ComfyUI install next to this course folder; change the path if yours differs.
"%~dp0..\..\ComfyUI_Week01\venv\Scripts\python.exe" "%~dp0words_to_srt.py" %1 %2 %3
