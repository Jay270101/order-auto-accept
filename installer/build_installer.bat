@echo off
setlocal EnableExtensions
cd /d "%~dp0"
set "PF=%ProgramFiles%"
set "PF86=%ProgramFiles(x86)%"
set "ROOT=%~dp0.."
title Order Auto Accept v2.5.1 - Build Installer

echo ============================================================
echo   Order Auto Accept v2.5.1 - Build Installer
echo   Builds the app folder and the installer .exe
echo   (c) Jay27.01.01 - Do not redistribute without permission
echo ============================================================
echo.

REM ---- 0) Make sure this file sits in the installer folder ----
if not exist "order_auto_accept.spec" goto :nofiles
if not exist "setup.iss" goto :nofiles

REM ---- 1) Find Python (py -3 or python) ----
set "PY="
where py >nul 2>nul
if not errorlevel 1 set "PY=py -3"
if not defined PY where python >nul 2>nul
if not defined PY if not errorlevel 1 set "PY=python"
if not defined PY goto :nopython
%PY% --version >nul 2>nul
if errorlevel 1 goto :nopython
echo [1/4] Python found:
%PY% --version
echo.

REM ---- 2) Install required packages and PyInstaller ----
echo [2/4] Installing required packages and PyInstaller... (internet connection needed)
%PY% -m pip install --upgrade pip >nul 2>nul
if exist "%ROOT%\requirements.txt" goto :doreq
echo    [WARN] requirements.txt was not found in the parent folder.
goto :reqdone
:doreq
%PY% -m pip install -r "%ROOT%\requirements.txt"
if errorlevel 1 goto :pipfail
:reqdone
%PY% -m pip install --upgrade pyinstaller
if errorlevel 1 goto :pipfail
echo.

REM ---- 3) Build the app folder with PyInstaller ----
echo [3/4] Building the app folder with PyInstaller... (1-3 minutes)
if exist "dist" rmdir /s /q "dist"
%PY% -m PyInstaller --noconfirm --clean --distpath "dist" --workpath "build" order_auto_accept.spec
if errorlevel 1 goto :pyifail
set "APPEXE="
for /d %%D in ("dist\*") do for %%F in ("%%~fD\*") do if /i "%%~xF"==".exe" set "APPEXE=%%~fF"
if not defined APPEXE goto :pyifail
echo    OK: %APPEXE%
echo.

REM ---- 4) Build the installer with Inno Setup (if installed) ----
set "ISCC="
if exist "%PF86%\Inno Setup 6\ISCC.exe" set "ISCC=%PF86%\Inno Setup 6\ISCC.exe"
if not defined ISCC if exist "%PF%\Inno Setup 6\ISCC.exe" set "ISCC=%PF%\Inno Setup 6\ISCC.exe"
if not defined ISCC if exist "%PF86%\Inno Setup 7\ISCC.exe" set "ISCC=%PF86%\Inno Setup 7\ISCC.exe"
if not defined ISCC if exist "%PF%\Inno Setup 7\ISCC.exe" set "ISCC=%PF%\Inno Setup 7\ISCC.exe"
if not defined ISCC if exist "%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" set "ISCC=%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"
if not defined ISCC if exist "%LOCALAPPDATA%\Programs\Inno Setup 7\ISCC.exe" set "ISCC=%LOCALAPPDATA%\Programs\Inno Setup 7\ISCC.exe"
if not defined ISCC for /f "delims=" %%I in ('where iscc 2^>nul') do if not defined ISCC set "ISCC=%%I"
if not defined ISCC goto :noinno

echo [4/4] Building the installer with Inno Setup...
REM ---- Make sure setup.iss is read as UTF-8 (add BOM if missing) ----
%PY% -c "import pathlib; p=pathlib.Path('setup.iss'); b=p.read_bytes(); p.write_bytes(b if b[:3]==b'\xef\xbb\xbf' else b'\xef\xbb\xbf'+b)"

set "HAS_KO="
if exist "%PF86%\Inno Setup 6\Languages\Korean.isl" set "HAS_KO=1"
if exist "%PF%\Inno Setup 6\Languages\Korean.isl" set "HAS_KO=1"
if exist "%PF86%\Inno Setup 7\Languages\Korean.isl" set "HAS_KO=1"
if exist "%PF%\Inno Setup 7\Languages\Korean.isl" set "HAS_KO=1"
if exist "%LOCALAPPDATA%\Programs\Inno Setup 6\Languages\Korean.isl" set "HAS_KO=1"
if exist "%LOCALAPPDATA%\Programs\Inno Setup 7\Languages\Korean.isl" set "HAS_KO=1"
if exist "Korean.isl" set "HAS_KO=1"
if defined HAS_KO goto :runiscc
echo    Downloading Korean language file (Korean.isl)...
powershell -NoProfile -ExecutionPolicy Bypass -Command "try { Invoke-WebRequest -UseBasicParsing 'https://raw.githubusercontent.com/jrsoftware/issrc/main/Files/Languages/Korean.isl' -OutFile '%~dp0Korean.isl' } catch { exit 1 }"
:runiscc
"%ISCC%" setup.iss
if errorlevel 1 goto :innofail
set "SETUPEXE="
for %%F in ("dist\*") do if /i "%%~xF"==".exe" set "SETUPEXE=%%~fF"
if not defined SETUPEXE goto :innofail

echo.
echo ============================================================
echo   DONE!  %SETUPEXE%
echo   Double-click that file to install the program.
echo   (c) Jay27.01.01 - Do not redistribute without permission
echo ============================================================
pause
exit /b 0

:nofiles
echo.
echo [ERROR] order_auto_accept.spec or setup.iss was not found here.
echo   Put build_installer.bat inside the installer folder (next to setup.iss)
echo   and double-click it again.
pause
exit /b 1

:nopython
echo.
echo [NOTICE] Python is not installed.
echo   1. Download Python from https://www.python.org/downloads/
echo   2. On the first installer screen, CHECK [Add python.exe to PATH]
echo   3. After installing, double-click this file again
pause
exit /b 1

:pipfail
echo.
echo [NOTICE] Failed to install the required packages or PyInstaller.
echo   - Check your internet connection and try again.
echo   - If it keeps failing, right-click this file and choose [Run as administrator].
pause
exit /b 1

:pyifail
echo.
echo [NOTICE] Could not build the app folder with PyInstaller.
echo   - Check the error message above.
echo   - If antivirus is blocking it, pause the antivirus and try again.
pause
exit /b 1

:innofail
echo.
echo [NOTICE] Failed to build the installer .exe.
echo   - Check the Inno Setup error message above.
pause
exit /b 1

:noinno
echo.
echo ============================================================
echo   [NOTICE] Inno Setup is not installed.
echo   The app folder was built: %APPEXE%
echo.
echo   To build the installer .exe too:
echo     1. Download Inno Setup 6 or 7 (free): https://jrsoftware.org/isdl.php
echo     2. Install it with the default options
echo     3. Double-click build_installer.bat again
echo ============================================================
pause
exit /b 0
