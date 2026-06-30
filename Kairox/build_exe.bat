@echo off
setlocal
cd /d "%~dp0"
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm kairox.spec
echo.
echo Kairox build complete. Open dist\Kairox\Kairox.exe
pause
