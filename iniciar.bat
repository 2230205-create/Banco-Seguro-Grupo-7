@echo off
cd /d "%~dp0"
python -m pip install mysql-connector-python
if errorlevel 1 (pause & exit /b 1)
set /p DB_USER=Usuario MySQL (root si se deja vacio): 
if "%DB_USER%"=="" set DB_USER=root
python simular.py
pause
