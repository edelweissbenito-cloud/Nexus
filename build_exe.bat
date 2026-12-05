@echo off
title Build ROB RUN Purple Demo
python -m pip install --upgrade pip
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --name ROB_RUN_Purple_Demo rob_run_purple_demo.py
echo.
echo Finished. Your EXE is in the dist folder.
pause
