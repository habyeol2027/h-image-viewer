@echo off
REM Build "dist\H Image Viewer\H Image Viewer.exe" (folder build: starts faster than --onefile,
REM and keeps the Qt DLLs replaceable as the LGPL requires).
REM   build_exe.bat      -> build and wait for a key
REM   build_exe.bat ci   -> build without waiting (GitHub Actions)
setlocal
cd /d "%~dp0"
set OUT=dist\H Image Viewer

REM ---- Tesseract OCR (tesseract folder, bundled as _internal\tesseract) ----
python tools\get_tesseract.py || goto :fail

python -m PyInstaller --noconfirm --clean --windowed --onedir ^
  --name "H Image Viewer" ^
  --icon assets\h_image_viewer.ico ^
  --add-data "assets\h_image_viewer.ico;assets" ^
  --add-data "assets\brand\habyeol_logo_256.png;assets\brand" ^
  --add-data "tesseract;tesseract" ^
  --exclude-module PySide6.QtWebEngineCore ^
  --exclude-module PySide6.QtWebEngineWidgets ^
  --exclude-module PySide6.QtQml ^
  --exclude-module PySide6.QtQuick ^
  --exclude-module PySide6.Qt3DCore ^
  --exclude-module PySide6.QtMultimedia ^
  h_image_viewer.py
if errorlevel 1 goto :fail

REM ---- license files next to the exe ----
if not exist "%OUT%\licenses" mkdir "%OUT%\licenses"
copy /y LICENSE "%OUT%\LICENSE.txt" >nul || goto :fail
copy /y THIRD_PARTY_NOTICES.txt "%OUT%\" >nul || goto :fail
copy /y README.md "%OUT%\" >nul || goto :fail
copy /y licenses\*.txt "%OUT%\licenses\" >nul || goto :fail
for /f "delims=" %%P in ('python -c "import sys,os;print(os.path.join(sys.base_prefix,'LICENSE.txt'))"') do set PYLIC=%%P
if exist "%PYLIC%" (
  copy /y "%PYLIC%" "%OUT%\licenses\Python-LICENSE.txt" >nul
) else (
  echo WARNING: Python LICENSE.txt not found: %PYLIC%
)
python tools\collect_licenses.py "%OUT%\licenses" || goto :fail

echo.
echo Done: %OUT%\H Image Viewer.exe
if /i not "%~1"=="ci" pause
exit /b 0

:fail
echo.
echo Build failed.
if /i not "%~1"=="ci" pause
exit /b 1
