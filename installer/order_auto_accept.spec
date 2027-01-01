# -*- mode: python ; coding: utf-8 -*-
"""주문자동수락 v2.5.4 — PyInstaller 설정 (설치파일용 단일 배포 폴더).

installer\\build_installer.bat 이 이 파일로 dist\\주문자동수락 폴더를 만듭니다.
  · gui.pyw 를 창 없는 프로그램(console=False)으로 묶습니다.
  · 아이콘: ..\\assets\\order_auto_accept.ico
  · 같이 들어가는 파일: main.py · updater.py · capture_button.py ·
    config.json · update_config.json · templates\\ · assets\\
  · 제작: Jay27.01.01 · 무단 재배포 금지
"""
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_submodules

HERE = Path(SPECPATH).resolve()
ROOT = HERE.parent
APP_NAME = "주문자동수락"

#: gui.pyw 가 동적으로 불러오는 모듈(main.py·updater.py) 안의 패키지까지 빠짐없이
hiddenimports = [
    "pyautogui",
    "cv2",
    "numpy",
    "PIL",
    "PIL.ImageGrab",
    "PIL.ImageTk",
    "keyboard",
    "mss",
    "tkinter",
    "tkinter.messagebox",
    "tkinter.font",
]
try:
    hiddenimports += collect_submodules("pyautogui")
except Exception:
    pass

#: 프로그램 파일 — PyInstaller 가 묶음 안(sys._MEIPASS = _internal)에 넣는다.
#: 사용자 설정(config.json · gui_state.json · templates\\ · logs\\)은
#: 처음 실행 때 %APPDATA%\\주문자동수락 으로 복사되어 그곳에 보관된다.
datas = [
    (str(ROOT / "main.py"), "."),
    (str(ROOT / "updater.py"), "."),
    (str(ROOT / "capture_button.py"), "."),
    (str(ROOT / "config.json"), "."),
    (str(ROOT / "update_config.json"), "."),
    (str(ROOT / "assets" / "order_auto_accept.ico"), "assets"),
    (str(ROOT / "assets" / "order_auto_accept.png"), "assets"),
    # v2.5.4: [?] 캡처 안내 창이 보여 주는 그림 — 설치본에 반드시 포함
    (str(ROOT / "assets" / "capture-guide.png"), "assets"),
    (str(ROOT / "templates"), "templates"),
]

a = Analysis(
    [str(ROOT / "gui.pyw")],
    pathex=[str(ROOT)],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name=APP_NAME,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    icon=str(ROOT / "assets" / "order_auto_accept.ico"),
)

# PyInstaller 5(a.zipfiles 있음) · 6/7(a.zipfiles 없음) 둘 다에서 동작
_collect_args = [exe, a.binaries]
if hasattr(a, "zipfiles"):
    _collect_args.append(a.zipfiles)
_collect_args.append(a.datas)

coll = COLLECT(
    *_collect_args,
    strip=False,
    upx=True,
    upx_exclude=[],
    name=APP_NAME,
)
