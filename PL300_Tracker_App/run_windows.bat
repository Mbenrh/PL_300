@echo off
where pythonw >nul 2>nul && (start "" pythonw "%~dp0pl300_tracker.py") || (python "%~dp0pl300_tracker.py")
