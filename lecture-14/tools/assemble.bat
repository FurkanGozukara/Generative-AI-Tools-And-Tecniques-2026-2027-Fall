@echo off
rem Assemble the Lecture 14 clip from its saved stages. Usage: assemble.bat dawn_settings.json
rem Uses the Python of the ComfyUI install next to this course folder; change the path if yours differs.
"%~dp0..\..\ComfyUI_Week01\venv\Scripts\python.exe" "%~dp0assemble.py" %1
