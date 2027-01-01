#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""주문자동수락 v2.1 — 배달앱 자동수락 (배민 · 쿠팡이츠 · 요기요 · 땡겨요)

templates/<앱>/ 폴더에 있는 버튼 이미지(.png/.jpg/.jpeg)를 주기적으로 화면에서 찾아,
설정에 따라 "감지 로그만 남기기"(dry_run=true, 기본값) 또는
"실제 클릭"(dry_run=false)을 합니다.

v2 에서 새로 바뀐 점
  · 버튼을 처음 찾은 뒤 initial_click_delay_sec(기본 2.5초)만큼 기다렸다가
    화면을 한 번 더 확인해서, 같은 자리에 버튼이 그대로 있을 때만 클릭합니다.
  · 화면 캡처에서 미니 창(주문자동수락 창) 영역은 빼고(마스킹) 찾습니다.
  · 한글 폴더 경로에서도 버튼 이미지를 읽고 저장합니다 (np.fromfile / tofile).

v2.1 추가
  · 멀티스케일 템플릿 매칭: config.json 의 multiscale.scales(기본 [0.8, 0.9, 1.0, 1.1, 1.25, 1.5])로
    화면 배율(Windows 125%/150% 등)이 다른 PC에서도 같은 버튼 사진을 찾습니다.
    1.0 배율을 먼저 검사해 빠르고, 점수가 높으면(>=0.97) 나머지 배율 검사를 건너뜁니다.

단축키 : F9 일시정지/재개,  F10 종료
긴급 중단: 마우스를 화면 왼쪽 위 모서리(0, 0)로 옮기기 (pyautogui FAILSAFE)
"""
from __future__ import annotations

import json
import logging
import sys
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"
TEMPLATES_DIR = BASE_DIR / "templates"
LOG_DIR = BASE_DIR / "logs"
LOG_PATH = LOG_DIR / "auto_accept.log"

APP_NAME = "주문자동수락"

# (폴더 이름, 화면 표시 이름)
APP_DEFS = [
    ("baemin", "배민"),
    ("coupang", "쿠팡이츠"),
    ("yogiyo", "요기요"),
    ("ddangyo", "땡겨요"),
]
APP_LABELS = dict(APP_DEFS)

TEMPLATE_EXTS = (".png", ".jpg", ".jpeg")

DEFAULTS = {
    "confidence": 0.85,
    "cooldown_sec": 5.0,
    "scan_interval_sec": 1.0,
    "initial_click_delay_sec": 2.5,
}

#: 대기 후 다시 확인했을 때 버튼 중심이 이 픽셀 수보다 멀어지면 "다른 버튼"으로 봅니다.
REMATCH_TOLERANCE_PX = 24

#: v2.1 멀티스케일 템플릿 매칭 기본값
#: 화면 배율(Windows 100/125/150% 등)이 다른 PC에서도 같은 버튼 사진이 잡히도록
#: 템플릿을 여러 배율로 줄이거나 늘려서 찾습니다. 1.0 을 먼저 검사합니다.
DEFAULT_SCALES = [0.8, 0.9, 1.0, 1.1, 1.25, 1.5]
DEFAULT_MULTISCALE = {"enabled": True, "scales": list(DEFAULT_SCALES)}
#: 이 점수 이상이면 "확실히 찾은 것"으로 보고 나머지 배율 검사를 건너뜁니다(속도).
MULTISCALE_EARLY_STOP = 0.97

DEFAULT_CONFIG = {
    "_설명": (
        "주문자동수락 v2.1 설정. dry_run이 true(기본값)이면 실제 클릭 없이 감지 로그만 남깁니다. "
        "실제 클릭을 켜려면 false로 바꾸거나 미니 창에서 [실전 모드]를 누르세요. "
        "multiscale.scales 는 버튼 사진을 찾을 때 함께 검사할 배율입니다(1.0 먼저 검사)."
    ),
    "dry_run": True,
    "restore_mouse": True,
    "multiscale": dict(DEFAULT_MULTISCALE),
    "defaults": dict(DEFAULTS),
    "apps": {
        "baemin": {"enabled": True, "label": "배민"},
        "coupang": {"enabled": True, "label": "쿠팡이츠"},
        "yogiyo": {"enabled": True, "label": "요기요"},
        "ddangyo": {"enabled": True, "label": "땡겨요"},
    },
}

_print_lock = threading.Lock()


def say(text: str = "") -> None:
    """콘솔 출력 (여러 스레드에서 불려도 줄이 섞이지 않게)."""
    with _print_lock:
        print(text, flush=True)


def enable_dpi_awareness() -> None:
    """윈도우 디스플레이 배율(125% 등)에서도 화면 캡처 좌표와 클릭 좌표를 일치시킴."""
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


enable_dpi_awareness()

try:
    import numpy as np
    import cv2
    import pyautogui
    import keyboard

    _IMPORT_ERROR = None
except Exception as _exc:  # 패키지 미설치 등
    np = cv2 = pyautogui = keyboard = None
    _IMPORT_ERROR = _exc


class ConfigError(Exception):
    pass


@dataclass
class TemplateImage:
    path: Path
    name: str
    gray: object


@dataclass
class AppSettings:
    key: str
    label: str
    enabled: bool
    confidence: float
    cooldown_sec: float
    scan_interval_sec: float
    initial_click_delay_sec: float = 2.5
    templates: list = field(default_factory=list)


@dataclass
class PendingClick:
    """버튼을 처음 본 시점. deadline 이 지나면 화면을 다시 확인한 뒤에만 클릭한다."""

    deadline: float
    x: int
    y: int
    score: float
    created: float


def as_bool(value, default: bool) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return bool(value)
    if isinstance(value, str):
        text = value.strip().lower()
        if text in ("true", "1", "yes", "y", "on"):
            return True
        if text in ("false", "0", "no", "n", "off"):
            return False
    return default


def clamp_float(value, default: float, lo: float, hi: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    if number != number:  # NaN
        return default
    return max(lo, min(hi, number))


def get_multiscale_settings(cfg: dict) -> dict:
    """config.json 의 multiscale 설정. 키가 없는 구버전 config 는 기본값(켜짐)으로 동작.

    반환: {"enabled": bool, "scales": [float, ...]} — scales 는 1.0 을 첫 번째로 두고,
    나머지는 가까운 배율 순(설정 순서 유지)으로 정리합니다.
    """
    raw = cfg.get("multiscale") if isinstance(cfg, dict) else None
    if not isinstance(raw, dict):
        raw = {}
    enabled = as_bool(raw.get("enabled", True), True)
    scales_in = raw.get("scales")
    scales = []
    if isinstance(scales_in, (list, tuple)):
        for value in scales_in:
            number = clamp_float(value, 0.0, 0.3, 3.0)
            if number <= 0:
                continue
            number = round(number, 4)
            if all(abs(number - s) > 1e-6 for s in scales):
                scales.append(number)
    if not scales:
        scales = list(DEFAULT_SCALES)
    # 1.0 을 반드시 포함하고 맨 앞에 둔다 (빠른 검사)
    if all(abs(1.0 - s) > 1e-6 for s in scales):
        scales.append(1.0)
    ordered = [1.0] + [s for s in scales if abs(s - 1.0) > 1e-6]
    return {"enabled": enabled, "scales": ordered}


def ordered_scales(scales) -> list:
    """검사 순서: 1.0 먼저, 나머지는 1.0 에 가까운 순서(같으면 원래 순서)."""
    if not scales:
        return [1.0]
    cleaned = []
    for value in scales:
        number = clamp_float(value, 0.0, 0.3, 3.0)
        if number <= 0:
            continue
        number = round(number, 4)
        if all(abs(number - s) > 1e-6 for s in cleaned):
            cleaned.append(number)
    if all(abs(1.0 - s) > 1e-6 for s in cleaned):
        cleaned.append(1.0)
    return sorted(cleaned, key=lambda s: (0 if abs(s - 1.0) <= 1e-6 else 1, abs(s - 1.0)))


# ---------------------------------------------------------------------------
# 한글(유니코드) 경로에서도 안전한 이미지 읽기/저장
#   cv2.imread / cv2.imwrite 는 윈도우에서 한글 경로를 못 읽는 경우가 있어
#   np.fromfile → cv2.imdecode, cv2.imencode → tofile 방식을 씁니다.
# ---------------------------------------------------------------------------
def imread_unicode(path, flags=None):
    """한글 경로에서도 읽는 cv2.imread 대체. 실패하면 None."""
    if cv2 is None or np is None:
        return None
    if flags is None:
        flags = cv2.IMREAD_COLOR
    try:
        data = np.fromfile(str(path), dtype=np.uint8)
    except (OSError, ValueError):
        return None
    if data.size == 0:
        return None
    try:
        return cv2.imdecode(data, flags)
    except Exception:
        return None


def imwrite_unicode(path, image, params=None) -> bool:
    """한글 경로에서도 저장하는 cv2.imwrite 대체. 성공하면 True."""
    if cv2 is None or np is None or image is None:
        return False
    path = Path(path)
    ext = path.suffix.lower() or ".png"
    if ext not in (".png", ".jpg", ".jpeg", ".bmp"):
        ext = ".png"
    try:
        ok, buffer = cv2.imencode(ext, image, params or [])
        if not ok:
            return False
        path.parent.mkdir(parents=True, exist_ok=True)
        buffer.tofile(str(path))
        return True
    except Exception:
        return False


def load_gray_unicode(path):
    """버튼 이미지를 흑백으로 읽는다. 한글 경로 지원 + 실패 시 None."""
    image = imread_unicode(path)
    if image is None:
        return None
    try:
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    except Exception:
        return None


# ---------------------------------------------------------------------------
# 미니 창 자기 영역 마스킹 (자기 화면의 글자·색을 버튼으로 오인식하지 않게)
# ---------------------------------------------------------------------------
def normalize_rect(rect):
    """(x, y, w, h) 또는 (x0, y0, x1, y1) → (x0, y0, x1, y1) 정수 사각형. 잘못된 값은 None."""
    if rect is None:
        return None
    try:
        values = [int(round(float(v))) for v in rect]
    except (TypeError, ValueError):
        return None
    if len(values) != 4:
        return None
    x, y, third, fourth = values
    # (x, y, w, h) 로 받는 것이 기본. w/h 가 음수면 (x0, y0, x1, y1) 로 해석.
    if third < 0 or fourth < 0:
        x0, x1 = sorted((x, third))
        y0, y1 = sorted((y, fourth))
    else:
        x0, y0, x1, y1 = x, y, x + third, y + fourth
    if x1 <= x0 or y1 <= y0:
        return None
    return x0, y0, x1, y1


def mask_rect(gray, rect, fill=None):
    """화면 흑백 이미지에서 rect 영역을 주변과 비슷한 회색으로 덮어 가린 사본을 돌려준다."""
    if gray is None or np is None:
        return gray
    bounds = normalize_rect(rect)
    if bounds is None:
        return gray
    screen_h, screen_w = gray.shape[:2]
    x0 = max(0, min(screen_w, bounds[0]))
    y0 = max(0, min(screen_h, bounds[1]))
    x1 = max(0, min(screen_w, bounds[2]))
    y1 = max(0, min(screen_h, bounds[3]))
    if x1 <= x0 or y1 <= y0:
        return gray
    out = gray.copy()
    if fill is None:
        try:
            fill = int(np.median(gray))
        except Exception:
            fill = 0
    out[y0:y1, x0:x1] = fill
    return out


def _exclude_top_left_ranges(score_shape, tmpl_w: int, tmpl_h: int, bounds):
    """템플릿 왼쪽 위 좌표 중 '제외 영역'과 겹치는 범위 (tx_lo, tx_hi, ty_lo, ty_hi)."""
    x0, y0, x1, y1 = bounds
    rows, cols = score_shape
    tx_lo = max(0, x0 - tmpl_w + 1)
    tx_hi = min(cols - 1, x1 - 1)
    ty_lo = max(0, y0 - tmpl_h + 1)
    ty_hi = min(rows - 1, y1 - 1)
    return tx_lo, tx_hi, ty_lo, ty_hi


def scale_template(template_gray, scale: float):
    """템플릿을 배율에 맞게 줄이거나 늘린다. scale == 1.0 이면 원본을 그대로 돌려준다."""
    try:
        factor = float(scale)
    except (TypeError, ValueError):
        factor = 1.0
    if abs(factor - 1.0) <= 1e-6:
        return template_gray
    h, w = template_gray.shape[:2]
    new_w = max(2, int(round(w * factor)))
    new_h = max(2, int(round(h * factor)))
    if new_w == w and new_h == h:
        return template_gray
    interpolation = cv2.INTER_AREA if factor < 1.0 else cv2.INTER_LINEAR
    try:
        return cv2.resize(template_gray, (new_w, new_h), interpolation=interpolation)
    except Exception:
        return template_gray


def _find_match_single(screen_gray, template_gray, confidence: float, exclude_rects=None):
    """한 배율의 템플릿으로 가장 비슷한 위치를 찾는다 (기존 단일 스케일 방식 그대로)."""
    screen_h, screen_w = screen_gray.shape[:2]
    tmpl_h, tmpl_w = template_gray.shape[:2]
    if tmpl_h < 2 or tmpl_w < 2 or tmpl_h > screen_h or tmpl_w > screen_w:
        return None
    scores = cv2.matchTemplate(screen_gray, template_gray, cv2.TM_CCOEFF_NORMED)
    scores = np.nan_to_num(scores, nan=-1.0, posinf=-1.0, neginf=-1.0)
    for rect in (exclude_rects or []):
        bounds = normalize_rect(rect)
        if bounds is None:
            continue
        tx_lo, tx_hi, ty_lo, ty_hi = _exclude_top_left_ranges(scores.shape, tmpl_w, tmpl_h, bounds)
        if tx_lo <= tx_hi and ty_lo <= ty_hi:
            scores[ty_lo:ty_hi + 1, tx_lo:tx_hi + 1] = -1.0
    _, max_score, _, max_loc = cv2.minMaxLoc(scores)
    if max_score < confidence:
        return None
    center_x = int(max_loc[0] + tmpl_w // 2)
    center_y = int(max_loc[1] + tmpl_h // 2)
    return float(max_score), center_x, center_y


def find_match(screen_gray, template_gray, confidence: float, exclude_rects=None, scales=None):
    """화면(흑백)에서 템플릿(흑백)이 가장 비슷한 위치를 찾는다.

    exclude_rects: [(x, y, w, h), ...] — 제외 영역과 조금이라도 겹치는 위치는 무시합니다.
    scales: None 이면 기존과 똑같이 1.0 배율만 검사합니다.
            [0.8, 0.9, 1.0, 1.25, ...] 를 주면 1.0 을 먼저 검사한 뒤 나머지 배율도 검사해
            가장 점수가 높은 결과를 돌려줍니다(멀티스케일 매칭).
            점수가 MULTISCALE_EARLY_STOP(0.97) 이상이면 곧바로 그 결과를 씁니다.
    반환: (유사도, 버튼 중심 x, 버튼 중심 y) 또는 None
    """
    if not scales:
        return _find_match_single(screen_gray, template_gray, confidence, exclude_rects)
    best = None
    for scale in ordered_scales(scales):
        scaled = scale_template(template_gray, scale)
        found = _find_match_single(screen_gray, scaled, confidence, exclude_rects)
        if found is None:
            continue
        if best is None or found[0] > best[0]:
            best = found
        if best[0] >= MULTISCALE_EARLY_STOP:
            break
    return best


def find_match_multiscale(screen_gray, template_gray, confidence: float, exclude_rects=None,
                          scales=None):
    """멀티스케일 매칭 편의 함수 (scales 를 안 주면 DEFAULT_SCALES 사용)."""
    return find_match(screen_gray, template_gray, confidence, exclude_rects=exclude_rects,
                      scales=scales or DEFAULT_SCALES)


def is_same_button(x1, y1, x2, y2, tolerance: int = REMATCH_TOLERANCE_PX) -> bool:
    """대기 전에 본 버튼 중심과 대기 후에 본 버튼 중심이 같은 자리인지."""
    try:
        return abs(int(x1) - int(x2)) <= tolerance and abs(int(y1) - int(y2)) <= tolerance
    except (TypeError, ValueError):
        return False


# ---------------------------------------------------------------------------
# config.json
# ---------------------------------------------------------------------------
def load_json_config(path: Path) -> dict:
    if not path.exists():
        say(f"[안내] config.json 파일이 없어 기본 설정으로 새로 만듭니다: {path}")
        path.write_text(
            json.dumps(DEFAULT_CONFIG, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        return json.loads(path.read_text(encoding="utf-8"))
    try:
        text = path.read_text(encoding="utf-8-sig")
    except OSError as exc:
        raise ConfigError(f"config.json 파일을 읽지 못했습니다: {exc}")
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ConfigError(
            f"config.json 형식이 올바르지 않습니다 (줄 {exc.lineno}, {exc.msg}). "
            "쉼표·따옴표가 빠지지 않았는지 확인해 주세요."
        )
    if not isinstance(data, dict):
        raise ConfigError("config.json의 최상위 내용은 { ... } 형태여야 합니다.")
    return data


def get_common_settings(cfg: dict) -> dict:
    """모든 앱에 공통으로 쓰는 defaults 값 (구버전 config에는 없는 키도 기본값으로 채움)."""
    defaults_cfg = cfg.get("defaults")
    if not isinstance(defaults_cfg, dict):
        defaults_cfg = {}
    return {
        "confidence": clamp_float(
            defaults_cfg.get("confidence", DEFAULTS["confidence"]),
            DEFAULTS["confidence"], 0.30, 0.99,
        ),
        "cooldown_sec": clamp_float(
            defaults_cfg.get("cooldown_sec", DEFAULTS["cooldown_sec"]),
            DEFAULTS["cooldown_sec"], 0.0, 3600.0,
        ),
        "scan_interval_sec": clamp_float(
            defaults_cfg.get("scan_interval_sec", DEFAULTS["scan_interval_sec"]),
            DEFAULTS["scan_interval_sec"], 0.1, 60.0,
        ),
        "initial_click_delay_sec": clamp_float(
            defaults_cfg.get("initial_click_delay_sec", DEFAULTS["initial_click_delay_sec"]),
            DEFAULTS["initial_click_delay_sec"], 0.0, 60.0,
        ),
    }


def build_app_settings(cfg: dict) -> list:
    common = get_common_settings(cfg)
    conf_default = common["confidence"]
    cool_default = common["cooldown_sec"]
    scan_default = common["scan_interval_sec"]
    delay_default = common["initial_click_delay_sec"]

    apps_cfg = cfg.get("apps")
    if not isinstance(apps_cfg, dict):
        apps_cfg = {}

    result = []
    for key, default_label in APP_DEFS:
        raw = apps_cfg.get(key)
        if not isinstance(raw, dict):
            raw = {}
        result.append(
            AppSettings(
                key=key,
                label=str(raw.get("label") or default_label),
                enabled=as_bool(raw.get("enabled", True), True),
                confidence=clamp_float(raw.get("confidence", conf_default), conf_default, 0.30, 0.99),
                cooldown_sec=clamp_float(raw.get("cooldown_sec", cool_default), cool_default, 0.0, 3600.0),
                scan_interval_sec=clamp_float(
                    raw.get("scan_interval_sec", scan_default), scan_default, 0.1, 60.0
                ),
                initial_click_delay_sec=clamp_float(
                    raw.get("initial_click_delay_sec", delay_default), delay_default, 0.0, 60.0
                ),
            )
        )
    return result


def list_template_paths(folder: Path) -> list:
    folder = Path(folder)
    if not folder.is_dir():
        return []
    return sorted(
        p for p in folder.iterdir()
        if p.is_file() and p.suffix.lower() in TEMPLATE_EXTS and not p.name.startswith(".")
    )


def load_templates(app_key: str, templates_dir: Path | None = None) -> list:
    """templates/<app_key>/*.png|jpg|jpeg 를 읽어 흑백 이미지로 준비 (한글 경로 지원)."""
    root = Path(templates_dir) if templates_dir is not None else TEMPLATES_DIR
    folder = root / app_key
    templates = []
    if not folder.is_dir():
        return templates
    for path in list_template_paths(folder):
        gray = load_gray_unicode(path)
        if gray is None:
            say(f"[경고] 이미지 파일을 읽지 못해 건너뜁니다: {path.name}")
            continue
        templates.append(TemplateImage(path=path, name=path.name, gray=gray))
    return templates


def setup_logger() -> logging.Logger:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("auto_accept")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
    file_handler = logging.FileHandler(LOG_PATH, encoding="utf-8")
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
    )
    logger.addHandler(file_handler)
    return logger


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    say("=" * 60)
    say("  주문자동수락 v2.1 — 배민 · 쿠팡이츠 · 요기요 · 땡겨요")
    say("=" * 60)

    if _IMPORT_ERROR is not None:
        say("")
        say(f"[오류] 필요한 패키지를 불러오지 못했습니다: {_IMPORT_ERROR}")
        say("        먼저 1_설치.bat 을 한 번 실행해 주세요.")
        return 1

    try:
        cfg = load_json_config(CONFIG_PATH)
    except ConfigError as exc:
        say(f"[오류] {exc}")
        return 1

    dry_run = as_bool(cfg.get("dry_run", True), True)
    apps = build_app_settings(cfg)
    logger = setup_logger()
    delay_sec = apps[0].initial_click_delay_sec if apps else DEFAULTS["initial_click_delay_sec"]
    multiscale = get_multiscale_settings(cfg)
    match_scales = multiscale["scales"] if multiscale["enabled"] else None

    say("")
    if dry_run:
        say("[안전 모드] dry_run = true  → 버튼을 찾아도 실제로 클릭하지 않고 기록만 남깁니다.")
        say('           실제 클릭을 켜려면 config.json 에서 "dry_run": false 로 바꾸세요.')
    else:
        say("[실제 동작] dry_run = false → 버튼을 찾으면 실제로 클릭합니다! (F9 일시정지 / F10 종료)")
    say(f"[대기] 버튼을 처음 본 뒤 {delay_sec:.1f}초 기다렸다가 화면을 한 번 더 확인하고 클릭합니다.")
    if match_scales:
        say("[멀티스케일] " + ", ".join(f"{s:g}" for s in match_scales) + " 배율 템플릿을 함께 검사합니다 (1.0 먼저).")
    else:
        say("[멀티스케일] 꺼짐 — 1.0 배율 템플릿만 검사합니다.")
    say("")
    say("등록된 버튼 이미지:")

    active_apps = []
    total_templates = 0
    for app in apps:
        if not app.enabled:
            say(f"  - {app.label:<6}: 사용 안 함 (enabled=false)")
            continue
        app.templates = load_templates(app.key)
        if not app.templates:
            say(f"  - {app.label:<6}: 0개  ← templates/{app.key} 폴더에 버튼 이미지가 없어 건너뜁니다.")
            continue
        names = ", ".join(t.name for t in app.templates)
        say(f"  - {app.label:<6}: {len(app.templates)}개 ({names})")
        active_apps.append(app)
        total_templates += len(app.templates)

    if not active_apps:
        say("")
        say("[안내] 감시할 버튼 이미지가 하나도 없습니다.")
        say("       2_버튼캡처.bat 을 실행해서 먼저 버튼 이미지를 만들어 주세요.")
        return 1

    state = {"paused": False, "stop": False}

    def toggle_pause() -> None:
        state["paused"] = not state["paused"]
        if state["paused"]:
            say("")
            say("⏸  일시정지됨 — 다시 시작하려면 F9 를 누르세요.")
            logger.info("일시정지 (F9)")
        else:
            say("▶  다시 시작합니다.")
            logger.info("재개 (F9)")

    def request_stop() -> None:
        state["stop"] = True
        logger.info("종료 요청 (F10)")
        say("")
        say("■  F10 — 프로그램을 종료합니다...")

    try:
        keyboard.add_hotkey("f9", toggle_pause)
        keyboard.add_hotkey("f10", request_stop)
    except Exception as exc:
        say(f"[경고] 단축키(F9/F10) 등록 실패: {exc}")
        say("       Ctrl+C 로 종료하세요. (관리자 권한으로 실행 중인 앱이 있으면 bat도 관리자 권한으로 실행)")

    pyautogui.FAILSAFE = True  # 마우스를 화면 왼쪽 위 모서리(0,0)로 옮기면 즉시 중단
    pyautogui.PAUSE = 0.05

    say("")
    say(f"감시를 시작합니다. (앱 {len(active_apps)}개 · 버튼 이미지 {total_templates}개)")
    say("  F9: 일시정지/재개   F10: 종료   긴급 중단: 마우스를 왼쪽 위 모서리로")
    say(f"  로그 파일: {LOG_PATH}")
    say("")
    logger.info(
        "시작 (dry_run=%s, apps=%s, templates=%d, initial_click_delay_sec=%.1f, multiscale=%s)",
        dry_run,
        ",".join(a.label for a in active_apps),
        total_templates,
        delay_sec,
        ",".join(f"{s:g}" for s in match_scales) if match_scales else "off",
    )

    # 앱별 마지막 스캔 시각 / (앱, 이미지)별 마지막 클릭·감지 시각 / 대기 중인 버튼
    last_scan = {app.key: float("-inf") for app in active_apps}
    last_action = {}
    pending: dict = {}
    exit_reason = "종료"

    def capture_gray():
        shot = pyautogui.screenshot()
        return cv2.cvtColor(np.asarray(shot.convert("RGB")), cv2.COLOR_RGB2GRAY)

    def do_action(app, tpl, score, x, y):
        """대기·재확인까지 끝난 뒤의 실제 동작 (테스트 모드 기록 또는 실제 클릭)."""
        nonlocal last_action
        last_action[(app.key, tpl.name)] = time.monotonic()
        if dry_run:
            say(
                f"[테스트 모드] 버튼 감지됨! {app.label} · {tpl.name} "
                f"(유사도 {score:.2f}) 위치=({x}, {y}) — 실제 클릭 안 함"
            )
            logger.info(
                "감지(테스트모드,클릭안함) app=%s image=%s confidence=%.2f pos=(%d,%d)",
                app.label, tpl.name, score, x, y,
            )
            return
        try:
            pyautogui.moveTo(x, y, duration=0.03)
            pyautogui.click()
        except pyautogui.FailSafeException:
            raise
        except Exception as exc:
            say(f"[오류] 클릭 실패 {app.label} · {tpl.name} 위치=({x}, {y}): {exc}")
            logger.info(
                "클릭실패 app=%s image=%s confidence=%.2f pos=(%d,%d) error=%s",
                app.label, tpl.name, score, x, y, exc,
            )
            return
        say(f"클릭! {app.label} · {tpl.name} (유사도 {score:.2f}) 위치=({x}, {y})")
        logger.info(
            "클릭 app=%s image=%s confidence=%.2f pos=(%d,%d)",
            app.label, tpl.name, score, x, y,
        )

    try:
        while not state["stop"]:
            if state["paused"]:
                pending.clear()
                time.sleep(0.1)
                continue

            now = time.monotonic()

            def _is_due(app) -> bool:
                if now - last_scan[app.key] >= app.scan_interval_sec:
                    return True
                for (pkey, _pname), item in pending.items():
                    if pkey == app.key and item.deadline <= now:
                        return True
                return False

            due_apps = [app for app in active_apps if _is_due(app)]
            if not due_apps:
                next_due = min(
                    [last_scan[app.key] + app.scan_interval_sec for app in active_apps]
                    + [item.deadline for item in pending.values()]
                )
                time.sleep(max(0.01, min(0.1, next_due - now)))
                continue

            try:
                screen_gray = capture_gray()
            except Exception as exc:
                logger.info("화면 캡처 실패: %s", exc)
                say(f"[오류] 화면 캡처 실패: {exc} — 1초 후 다시 시도합니다.")
                time.sleep(1.0)
                continue

            for app in due_apps:
                last_scan[app.key] = now
                if state["paused"] or state["stop"]:
                    break
                for tpl in app.templates:
                    key = (app.key, tpl.name)
                    item = pending.get(key)

                    if item is not None:
                        if now < item.deadline:
                            continue
                        # 대기 끝 → 지금 막 찍은 화면으로 한 번 더 확인
                        pending.pop(key, None)
                        again = find_match(screen_gray, tpl.gray, app.confidence,
                                           scales=match_scales)
                        if again is None:
                            say(f"대기 중 사라짐 — 클릭 안 함 ({app.label} · {tpl.name})")
                            logger.info("대기후 사라짐(클릭안함) app=%s image=%s", app.label, tpl.name)
                            continue
                        score2, x2, y2 = again
                        if not is_same_button(item.x, item.y, x2, y2):
                            say(f"대기 중 위치가 바뀜 — 클릭 안 함 ({app.label} · {tpl.name})")
                            logger.info(
                                "대기후 위치변경(클릭안함) app=%s image=%s before=(%d,%d) after=(%d,%d)",
                                app.label, tpl.name, item.x, item.y, x2, y2,
                            )
                            continue
                        do_action(app, tpl, score2, x2, y2)
                        continue

                    found = find_match(screen_gray, tpl.gray, app.confidence,
                                       scales=match_scales)
                    if found is None:
                        continue
                    score, x, y = found
                    previous = last_action.get(key)
                    if previous is not None and (now - previous) < app.cooldown_sec:
                        continue

                    if delay_sec <= 0:
                        do_action(app, tpl, score, x, y)
                        continue

                    pending[key] = PendingClick(
                        deadline=now + delay_sec, x=x, y=y, score=score, created=now
                    )
                    say(
                        f"버튼 감지 — {delay_sec:.1f}초 뒤 다시 확인합니다 ({app.label} · {tpl.name}, "
                        f"유사도 {score:.2f}, 위치=({x}, {y}))"
                    )
                    logger.info(
                        "감지대기 app=%s image=%s confidence=%.2f pos=(%d,%d) delay=%.1f",
                        app.label, tpl.name, score, x, y, delay_sec,
                    )
    except pyautogui.FailSafeException:
        exit_reason = "긴급 중단 (FAILSAFE: 마우스가 화면 왼쪽 위 모서리)"
        say("")
        say("🛑 마우스가 화면 왼쪽 위 모서리에 닿아 긴급 중단했습니다.")
        logger.info("긴급 중단 (FAILSAFE)")
    except KeyboardInterrupt:
        exit_reason = "종료 (Ctrl+C)"
        say("")
        say("Ctrl+C — 프로그램을 종료합니다.")
        logger.info("종료 (Ctrl+C)")
    finally:
        try:
            keyboard.unhook_all_hotkeys()
        except Exception:
            pass
        if state["stop"] and exit_reason == "종료":
            exit_reason = "종료 (F10)"
        logger.info("종료: %s", exit_reason)
        say(f"프로그램을 종료했습니다. (기록: {LOG_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
