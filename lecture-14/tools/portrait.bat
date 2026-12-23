@echo off
rem Portrait 9:16 copies (crop and pad) of the finished clip. Usage: portrait.bat dawn_settings.json
"%~dp0..\..\ComfyUI_Week01\venv\Scripts\python.exe" "%~dp0portrait.py" %1
