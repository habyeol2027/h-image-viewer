@echo off
REM Build dist\H-Image-Viewer-<version>-Setup.exe with Inno Setup 6.
REM Run build_exe.bat first (the installer packs "dist\H Image Viewer").
REM   build_installer.bat      -> build and wait for a key
REM   build_installer.bat ci   -> build without waiting (GitHub Actions)
setlocal
cd /d "%~dp0"

if not exist "dist\H Image Viewer\H Image Viewer.exe" (
  echo dist\H Image Viewer\H Image Viewer.exe not found. Run build_exe.bat first.
  goto :fail
)

REM version = __version__ in h_image_viewer.py
set VER=
for /f "tokens=3" %%V in ('findstr /b /c:"__version__" h_image_viewer.py') do set VER=%%~V
if "%VER%"=="" goto :fail

set ISCC=
for %%I in (ISCC.exe) do if not "%%~$PATH:I"=="" set "ISCC=%%~$PATH:I"
if not defined ISCC if exist "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if not defined ISCC if exist "%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" set "ISCC=%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"
if not defined ISCC (
  echo Inno Setup 6 not found. Install it: winget install JRSoftware.InnoSetup
  goto :fail
)

"%ISCC%" /Q /DAppVersion=%VER% installer\HImageViewer.iss
if errorlevel 1 goto :fail

echo.
echo Done: dist\H-Image-Viewer-%VER%-Setup.exe
if /i not "%~1"=="ci" pause
exit /b 0

:fail
echo.
echo Installer build failed.
if /i not "%~1"=="ci" pause
exit /b 1
