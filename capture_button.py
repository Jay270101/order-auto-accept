#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""버튼 이미지 캡처 도우미 — 주문자동수락 v2 (배민 · 쿠팡이츠 · 요기요 · 땡겨요)

실행하면 앱을 고른 뒤, 반투명 전체화면 오버레이에서 마우스로 드래그한 영역을
templates/<앱>/<이름>.png 로 저장합니다.  Esc = 취소
v2: 바탕화면 한글 폴더에서도 저장되도록 cv2.imencode(...).tofile(path) 방식을 씁니다.
"""
from __future__ import annotations

import os
import sys
import time
from pathlib import Path

# v2.5.0: 설치본(%APPDATA%\주문자동수락)에서는 gui.pyw 가 OAA_DATA_DIR 를 넘겨준다.
# 일반 폴더 실행이면 예전처럼 이 파일이 있는 폴더를 그대로 쓴다.
BASE_DIR = Path(os.environ.get("OAA_DATA_DIR") or Path(__file__).resolve().parent)
TEMPLATES_DIR = BASE_DIR / "templates"

APP_MENU = [
    ("1", "baemin", "배민"),
    ("2", "coupang", "쿠팡이츠"),
    ("3", "yogiyo", "요기요"),
    ("4", "ddangyo", "땡겨요"),
]

INVALID_CHARS = set('<>:"/\\|?*')


def save_png_unicode(path, pil_image) -> bool:
    """한글 경로에서도 저장되는 PNG 저장 (cv2.imencode → tofile, 실패 시 Pillow 저장)."""
    path = Path(path)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        return False
    try:
        import numpy as np
        import cv2

        rgb = np.asarray(pil_image.convert("RGB"))
        bgr = rgb[:, :, ::-1]
        ok, buffer = cv2.imencode(".png", np.ascontiguousarray(bgr))
        if ok:
            buffer.tofile(str(path))
            return True
    except Exception:
        pass
    try:
        pil_image.save(path, "PNG")
        return True
    except Exception:
        return False


def say(text: str = "") -> None:
    print(text, flush=True)


def enable_dpi_awareness() -> None:
    """윈도우 디스플레이 배율(125% 등)에서도 오버레이 좌표와 캡처 좌표를 일치시킴."""
    if sys.platform != "win32":
        return
    try:
        import ctypes

        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(2)  # PROCESS_PER_MONITOR_DPI_AWARE
        except Exception:
            ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass


def choose_app():
    """앱 선택. (폴더 key, 표시 이름) 또는 None(종료)."""
    while True:
        say("")
        say("어느 앱의 버튼을 캡처할까요?")
        for num, _key, label in APP_MENU:
            say(f"  {num}. {label}")
        say("  0. 종료")
        choice = input("번호를 입력하세요: ").strip()
        if choice == "0":
            return None
        for num, key, label in APP_MENU:
            if choice in (num, key, label):
                return key, label
        say("  → 1~4 중 하나를 입력해 주세요.")


def ask_image_name(label: str):
    """저장할 이미지 이름 입력. None 이면 취소."""
    while True:
        raw = input(f"[{label}] 저장할 이미지 이름 (예: accept · Enter=accept · 취소=q): ").strip()
        if raw.lower() == "q":
            return None
        if raw == "":
            raw = "accept"
        if raw.lower().endswith(".png"):
            raw = raw[:-4]
        raw = raw.strip().replace(" ", "_")
        if not raw or raw in (".", "..") or any(ch in INVALID_CHARS for ch in raw):
            say('  → 사용할 수 없는 파일 이름입니다. (\\ / : * ? " < > | 문자는 쓸 수 없습니다)')
            continue
        if len(raw) > 60:
            say("  → 이름이 너무 깁니다. 60자 이내로 입력해 주세요.")
            continue
        return raw


def select_area(root, tk, screen_w: int, screen_h: int):
    """반투명 전체화면 오버레이에서 드래그한 영역을 (left, top, right, bottom) 로 반환.

    Esc 또는 오른쪽 클릭으로 취소하면 None.
    """
    result = {"rect": None}

    top = tk.Toplevel(root)
    top.overrideredirect(True)
    top.geometry(f"{screen_w}x{screen_h}+0+0")
    top.attributes("-topmost", True)
    top.attributes("-alpha", 0.35)
    top.configure(bg="#101010")

    canvas = tk.Canvas(top, bg="#101010", cursor="crosshair", highlightthickness=0, bd=0)
    canvas.pack(fill="both", expand=True)

    canvas.create_text(
        screen_w // 2,
        48,
        text="마우스를 드래그해서 버튼 영역을 선택하세요   (Esc = 취소)",
        fill="#ffffff",
        font=("맑은 고딕", 18, "bold"),
    )
    rect_id = canvas.create_rectangle(0, 0, 0, 0, outline="#ff3b30", width=3, state="hidden")
    size_id = canvas.create_text(
        0, 0, text="", fill="#ffe066", font=("맑은 고딕", 13, "bold"), state="hidden"
    )

    drag = {"x0": 0, "y0": 0, "active": False}

    def finish(rect):
        result["rect"] = rect
        try:
            top.grab_release()
        except Exception:
            pass
        try:
            top.destroy()
        except Exception:
            pass

    def on_press(event):
        drag["x0"], drag["y0"], drag["active"] = event.x, event.y, True
        top.attributes("-alpha", 0.55)
        canvas.itemconfigure(rect_id, state="normal")
        canvas.itemconfigure(size_id, state="normal")
        canvas.coords(rect_id, event.x, event.y, event.x, event.y)

    def on_move(event):
        if not drag["active"]:
            return
        x0, y0 = drag["x0"], drag["y0"]
        canvas.coords(rect_id, x0, y0, event.x, event.y)
        w, h = abs(event.x - x0), abs(event.y - y0)
        ty = min(y0, event.y) - 16
        if ty < 20:
            ty = max(y0, event.y) + 16
        canvas.coords(size_id, min(x0, event.x), ty)
        canvas.itemconfigure(size_id, text=f"{w} x {h} px")

    def on_release(event):
        if not drag["active"]:
            return
        drag["active"] = False
        x0, y0 = drag["x0"], drag["y0"]
        left, right = sorted((x0, event.x))
        top_y, bottom = sorted((y0, event.y))
        if right - left < 6 or bottom - top_y < 6:
            # 너무 작은 영역 → 다시 드래그
            canvas.itemconfigure(rect_id, state="hidden")
            canvas.itemconfigure(size_id, state="hidden")
            top.attributes("-alpha", 0.35)
            return
        finish((left, top_y, right, bottom))

    def on_cancel(_event=None):
        finish(None)

    canvas.bind("<ButtonPress-1>", on_press)
    canvas.bind("<B1-Motion>", on_move)
    canvas.bind("<ButtonRelease-1>", on_release)
    canvas.bind("<Button-3>", on_cancel)
    top.bind("<Escape>", on_cancel)

    top.update_idletasks()
    top.focus_force()
    canvas.focus_set()
    try:
        top.grab_set()
    except Exception:
        pass

    root.wait_window(top)
    return result["rect"]


def save_capture(root, tk, ImageGrab, key: str, label: str, name: str) -> bool:
    """오버레이로 영역을 선택받아 templates/<key>/<name>.png 로 저장."""
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    say("")
    say(f"[{label}] 버튼이 보이는 화면에서, 버튼 부분을 마우스로 드래그하세요. (Esc: 취소)")

    # 오버레이를 띄우기 전에 현재 화면을 미리 캡처 (오버레이가 찍히지 않도록)
    root.update()
    shot = ImageGrab.grab()
    time.sleep(0.05)

    rect = select_area(root, tk, screen_w, screen_h)
    if rect is None:
        say("→ 캡처를 취소했습니다.")
        return False

    left, top_y, right, bottom = rect

    # Tk 좌표와 캡처 이미지 크기가 다르면(배율 문제) 비율을 맞춰 자름
    scale_x = shot.size[0] / float(screen_w)
    scale_y = shot.size[1] / float(screen_h)
    box = (
        int(round(left * scale_x)),
        int(round(top_y * scale_y)),
        int(round(right * scale_x)),
        int(round(bottom * scale_y)),
    )
    crop = shot.crop(box).convert("RGB")

    dest_dir = TEMPLATES_DIR / key
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"{name}.png"

    if dest.exists():
        rel = dest.relative_to(BASE_DIR)
        answer = input(f"  {rel} 파일이 이미 있습니다. 덮어쓸까요? (y/n): ").strip().lower()
        if answer not in ("y", "yes", "ㅛ"):
            say("→ 덮어쓰지 않았습니다.")
            return False

    if not save_png_unicode(dest, crop):
        say("  → 저장에 실패했습니다. 폴더 권한과 디스크 공간을 확인해 주세요.")
        return False
    rel = dest.relative_to(BASE_DIR)
    say(f"✔ 저장 완료: {rel}  ({crop.width} x {crop.height} px)")
    say("  → 미니 창을 쓰고 있다면 [새로고침] 을 누르세요. 콘솔 버전은 3_실행.bat 을 다시 시작하세요.")
    return True


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    enable_dpi_awareness()

    say("=" * 60)
    say("  주문자동수락 — 버튼 이미지 캡처 도우미 (배민 · 쿠팡이츠 · 요기요 · 땡겨요)")
    say("=" * 60)
    say("화면에 있는 버튼을 드래그해서 templates 폴더에 그림(.png)으로 저장합니다.")
    say("저장한 그림을 주문자동수락(4_주문자동수락.bat / 3_실행.bat)이 화면에서 찾아 클릭합니다.")

    try:
        import tkinter as tk
        from PIL import ImageGrab
    except Exception as exc:
        say("")
        say(f"[오류] 화면 캡처에 필요한 도구를 불러오지 못했습니다: {exc}")
        say("        먼저 1_설치.bat 을 실행해 주세요. (Tkinter는 파이썬에 기본 포함입니다)")
        return 1

    root = tk.Tk()
    root.withdraw()
    try:
        while True:
            picked = choose_app()
            if picked is None:
                break
            key, label = picked
            name = ask_image_name(label)
            if name is None:
                continue

            saved = save_capture(root, tk, ImageGrab, key, label, name)
            if not saved:
                continue

            while True:
                again = input("다른 버튼도 계속 캡처할까요? (Enter: 계속 / q: 종료): ").strip().lower()
                if again in ("", "y", "yes", "ㅛ"):
                    break
                if again == "q":
                    say("")
                    say("캡처를 마쳤습니다. 이제 4_주문자동수락.bat 을 실행하세요.")
                    return 0
                say("  → Enter(계속) 또는 q(종료)를 입력해 주세요.")
    except (KeyboardInterrupt, EOFError):
        say("")
        say("입력이 중단되어 종료합니다.")
    finally:
        try:
            root.destroy()
        except Exception:
            pass

    say("")
    say("캡처 도우미를 종료했습니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
