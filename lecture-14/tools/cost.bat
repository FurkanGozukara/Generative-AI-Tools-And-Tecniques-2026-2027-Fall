@echo off
rem Cost per accepted result. Usage: cost.bat ..\evaluation\cost_settings.json
rem Uses the Python of the ComfyUI install next to this course folder; change the path if yours differs.
"%~dp0..\..\ComfyUI_Week01\venv\Scripts\python.exe" "%~dp0cost.py" %*
