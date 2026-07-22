@echo off
if exist v1\Scripts\python.exe (
    v1\Scripts\python.exe main.py
) else if exist venv\Scripts\python.exe (
    venv\Scripts\python.exe main.py
) else (
    python main.py
)
pausese