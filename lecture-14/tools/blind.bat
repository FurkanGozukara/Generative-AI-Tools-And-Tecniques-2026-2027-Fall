@echo off
rem Blind comparison. Usage: blind.bat make ..\evaluation\blind_settings.json  or  blind.bat reveal ..\evaluation\blind_settings.json
rem Uses the Python of the ComfyUI install next to this course folder; change the path if yours differs.
"%~dp0..\..\ComfyUI_Week01\venv\Scripts\python.exe" "%~dp0blind.py" %*
