@echo off
chcp 65001 >nul
cd /d "%~dp0"
title 주문자동수락

if not exist "gui.pyw" goto :nogui
if not exist "main.py" goto :nomain

set "PYW="
where pythonw >nul 2>nul
if not errorlevel 1 set "PYW=pythonw"
if not defined PYW (
  where pyw >nul 2>nul
  if not errorlevel 1 set "PYW=pyw -3"
)

set "PY="
where python >nul 2>nul
if not errorlevel 1 set "PY=python"
if not defined PY (
  where py >nul 2>nul
  if not errorlevel 1 set "PY=py -3"
)
if defined PY (
  %PY% --version >nul 2>nul
  if errorlevel 1 set "PY="
)
if not defined PYW if defined PY set "PYW=%PY%"
if not defined PYW goto :nopython

rem ---- 필요한 패키지가 없으면 처음 한 번만 자동 설치 (인터넷 필요) ----
if not defined PY goto :run
%PY% -c "import pyautogui, cv2, PIL, numpy, keyboard" >nul 2>nul
if errorlevel 1 goto :install

:run
start "" %PYW% "gui.pyw"
exit /b 0

:install
echo ============================================================
echo   주문자동수락 - 필요한 패키지 설치 (처음 한 번만, 인터넷 필요)
echo ============================================================
echo.
%PY% -m pip install --upgrade pip
%PY% -m pip install -r requirements.txt
if errorlevel 1 (
  echo.
  echo 기본 설치에 실패해 사용자 폴더에 다시 설치해 봅니다...
  %PY% -m pip install --user -r requirements.txt
)
if errorlevel 1 goto :installfail
echo.
echo 설치가 끝났습니다. 주문자동수락을 시작합니다...
echo.
goto :run

:nopython
echo.
echo [안내] 파이썬(Python)을 찾지 못했습니다.
echo   - https://www.python.org/downloads/ 에서 파이썬을 설치해 주세요.
echo     (설치 첫 화면에서 [Add python.exe to PATH] 체크 필수)
echo   - 설치가 끝나면 이 창을 닫고 주문자동수락.bat 을 다시 더블클릭하세요.
echo.
pause
exit /b 1

:installfail
echo.
echo [안내] 패키지 설치에 실패했습니다. 인터넷 연결을 확인한 뒤 다시 실행해 주세요.
echo   - 직접 설치: python -m pip install -r requirements.txt
echo.
pause
exit /b 1

:nogui
echo.
echo [안내] gui.pyw 파일이 이 폴더에 없습니다.
echo   - 압축을 풀 때 파일이 모두 같은 폴더에 들어가도록 다시 풀어 주세요.
echo.
pause
exit /b 1

:nomain
echo.
echo [안내] main.py 를 찾지 못했습니다.
echo   - 이 파일(주문자동수락.bat)은 main.py, config.json, templates 가 있는 폴더에 넣어서 실행해야 합니다.
echo.
pause
exit /b 1
