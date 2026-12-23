@echo off
rem Frames, SSIM and a contact sheet. Usage: frame_check.bat clip.mp4  or  frame_check.bat source.mp4 repaired.mp4
"%~dp0..\..\ComfyUI_Week01\venv\Scripts\python.exe" "%~dp0frame_check.py" %*
