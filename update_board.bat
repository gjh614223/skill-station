@echo off
cd /d "%~dp0"
echo Updating Skill Station board...
python update_board.py
if errorlevel 1 pause
