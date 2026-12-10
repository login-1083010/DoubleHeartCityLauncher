@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo [1/4] Installing required packages...
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
if errorlevel 1 (
  echo Package installation failed.
  pause
  exit /b 1
)

echo [2/4] Removing old build files...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist DoubleHeartCityLauncher.spec del /q DoubleHeartCityLauncher.spec

echo [3/4] Building EXE with the Double Heart City icon...
py -m PyInstaller --noconfirm --clean --onefile --windowed --name DoubleHeartCityLauncher --icon "%CD%\assets\double_heart.ico" --add-data "%CD%\assets;assets" launcher.py
if errorlevel 1 (
  echo Build failed.
  pause
  exit /b 1
)

echo [4/4] Done!
echo EXE: %CD%\dist\DoubleHeartCityLauncher.exe
echo The EXE now embeds assets\double_heart.ico as its Windows file icon.
pause
