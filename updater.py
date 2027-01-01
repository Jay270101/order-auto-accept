#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""주문자동수락 v2.5.2 — 자동 업데이트 (GitHub Releases)

미니 창 헤더의 [업데이트 확인] 버튼이 이 모듈을 부릅니다.

    update_config.json
        current_version : 지금 설치된 버전 (예: "2.5.2")
        repo_url        : GitHub 저장소 주소 (예: https://github.com/아이디/저장소)
        manifest_url    : version.json 주소 (비워 두면 repo_url 로 자동 계산)
        asset_name      : 릴리즈에 올린 압축 파일 이름 (기본 delivery-auto-accept-v2.zip)

    version.json (GitHub Releases 에 올리는 파일)
        {
          "version": "2.5.2",
          "download_url": "https://github.com/.../releases/download/v2.5.2/delivery-auto-accept-v2.zip",
          "sha256": "…(선택)",
          "installer_url": "https://github.com/.../releases/download/v2.5.2/OrderAutoAccept_Setup.exe",
          "installer_sha256": "…(선택)",
          "notes": "바뀐 점 (선택)"
        }

업데이트를 적용할 때 — 두 가지 경로가 있습니다.
  1) 설치본(.exe · PyInstaller frozen 실행) — v2.5.2
       · version.json 의 installer_url(없으면 repo_url + 릴리즈 태그) 로
         OrderAutoAccept_Setup.exe 를 %TEMP%\\order_auto_accept_update\\ 에 내려받고
         MZ 서명 · 최소 크기 · installer_sha256 을 검사합니다.
       · launch_installer() 가 /SILENT /CLOSEAPPLICATIONS /RESTARTAPPLICATIONS 로 실행하고,
         앱은 스스로 종료합니다. 설치가 끝나면 setup.iss [Run] 이 프로그램을 다시 켭니다.
         설치는 Program Files 에만 쓰고, 사용자 설정(%APPDATA%\\주문자동수락)은 건드리지 않습니다.
  2) 파이썬(.py) 실행 — 예전 그대로 .zip 을 받아 아래 규칙으로 적용합니다.
       · templates\\ 폴더(버튼 사진)는 새 릴리즈 내용으로 통째로 덮어씁니다.
       · config.json(사용자가 고른 ON/OFF·슬라이더 값)과 gui_state.json(테마·창 위치·오늘 건수),
         update_config.json(GitHub 주소)은 그대로 보존합니다.
       · 먼저 backup\\v<옛버전>_<시각>\\ 폴더에 백업하고, 도중에 실패하면 백업으로 되돌립니다(롤백).
       · logs\\ 폴더는 건드리지 않습니다(기록 유지).

이 파일은 tkinter 를 쓰지 않습니다. 그래서 콘솔/테스트에서 그대로 실행해 볼 수 있습니다.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
UPDATE_CONFIG_PATH = BASE_DIR / "update_config.json"

APP_NAME = "주문자동수락"
FALLBACK_VERSION = "2.1.0"
DEFAULT_ASSET_NAME = "delivery-auto-accept-v2.zip"

# ---- v2.5.2: 설치본(.exe) 자동 업데이트 ---------------------------------------
#: GitHub Releases 에 올리는 설치 파일 이름 (ASCII — 한글 파일명은 Releases 가 보존하지 못한다)
INSTALLER_EXE_NAME = "OrderAutoAccept_Setup.exe"
#: 설치 파일 최소 크기(바이트). PyInstaller 앱이 통째로 들어 있어 실제로는 수십 MB 다.
INSTALLER_MIN_BYTES = 1024 * 1024
#: 내려받은 설치 파일을 두는 %TEMP% 아래 폴더 이름
INSTALLER_UPDATE_DIR_NAME = "order_auto_accept_update"
#: 조용한 설치는 진행 창만 보이고(마법사 없음), 실행 중인 앱을 닫고(/CLOSEAPPLICATIONS), 끝나면 다시 켜려고 시도한다
INSTALLER_SILENT_ARGS = ("/SILENT", "/CLOSEAPPLICATIONS", "/RESTARTAPPLICATIONS")

# ---- v2.5.0: 원격 스위치 · 공지 (status.json) --------------------------------
#: status.json 기본 주소 — GitHub main 브랜치의 status.json 을 그대로 읽는다
DEFAULT_STATUS_URL = "https://raw.githubusercontent.com/Jay270101/order-auto-accept/main/status.json"
#: status.json 확인 제한 시간(초) — 이 시간이 지나면 실패로 보고 앱을 막지 않는다
STATUS_TIMEOUT_SEC = 4.0
#: status.json 이 없거나 깨졌을 때의 안전한 기본값 (앱을 막지 않는다)
DEFAULT_STATUS = {
    "enabled": True,
    "min_version": "",
    "notice_title": "",
    "notice_message": "",
    "contact_note": "",
}

#: 업데이트해도 사용자 것을 그대로 두는 파일·폴더 (이름 기준, 최상위에서만 판단)
PRESERVE_NAMES = {
    "config.json",
    "config.json.bak",
    "gui_state.json",
    "update_config.json",
    "logs",
    "backup",
}
#: 새 릴리즈 내용으로 통째로 갈아 끼우는 폴더
TEMPLATES_DIR_NAME = "templates"

#: 업데이트 zip 에 반드시 있어야 하는 파일 (깨진 zip 을 거르는 최소 검사)
REQUIRED_IN_ZIP = ("main.py", "gui.pyw", "config.json")

USER_AGENT = "OrderAutoAcceptUpdater/2.1"


class UpdateError(Exception):
    """업데이트 확인/적용 중 생긴 문제 (사용자에게 그대로 보여 줄 수 있는 문구)."""


# ---------------------------------------------------------------------------
# 1) 버전 비교
# ---------------------------------------------------------------------------
def parse_version(text) -> tuple:
    """'2.2.0' · 'v2.2.0' · '2.2' → (2, 2, 0) 처럼 숫자 묶음으로 바꾼다. 형식이 이상하면 ().

    뒤에 붙은 '-beta1' 같은 꼬리표는 버전 숫자에 넣지 않는다.
    """
    if text is None:
        return ()
    match = re.match(r"\s*[vV]?(\d+(?:\.\d+)*)", str(text))
    if not match:
        return ()
    parts = [int(n) for n in match.group(1).split(".")[:4]]
    while len(parts) < 3:
        parts.append(0)
    return tuple(parts)


def is_newer(remote_version, local_version) -> bool:
    """remote 가 local 보다 새 버전이면 True. (2.1.0 < 2.2.0 → True, 같은 버전 → False)"""
    remote = parse_version(remote_version)
    local = parse_version(local_version)
    if not remote:
        return False
    if not local:
        return True
    length = max(len(remote), len(local))
    remote += (0,) * (length - len(remote))
    local += (0,) * (length - len(local))
    return remote > local


def version_text(version) -> str:
    """(2, 2, 0) → '2.2.0' / '2.2.0' → '2.2.0'"""
    if isinstance(version, (tuple, list)):
        return ".".join(str(int(n)) for n in version)
    return str(version).strip()


# ---------------------------------------------------------------------------
# 2) update_config.json
# ---------------------------------------------------------------------------
def load_update_config(path: Path = UPDATE_CONFIG_PATH) -> dict:
    """update_config.json 을 읽는다. 없거나 깨졌으면 기본값(주소 비어 있음)을 돌려준다."""
    path = Path(path)
    data = {}
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    return {
        "current_version": str(data.get("current_version") or FALLBACK_VERSION),
        "repo_url": str(data.get("repo_url") or "").strip(),
        "manifest_url": str(data.get("manifest_url") or "").strip(),
        "status_url": str(data.get("status_url") or "").strip(),
        "asset_name": str(data.get("asset_name") or DEFAULT_ASSET_NAME).strip() or DEFAULT_ASSET_NAME,
        "notes": data.get("notes") if isinstance(data.get("notes"), str) else "",
    }


def save_update_config(cfg: dict, path: Path = UPDATE_CONFIG_PATH) -> dict:
    """update_config.json 의 값만 조용히 갱신한다 (다른 키·설명 보존)."""
    path = Path(path)
    raw = {}
    try:
        raw = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        raw = {}
    if not isinstance(raw, dict):
        raw = {}
    if "_설명" not in raw:
        raw["_설명"] = (
            "주문자동수락 자동 업데이트 설정입니다. repo_url 에 GitHub 저장소 주소를 넣으면 "
            "미니 창의 [업데이트 확인] 버튼이 동작합니다. current_version 은 지금 설치된 버전입니다."
        )
    for key in ("current_version", "repo_url", "manifest_url", "status_url", "asset_name", "notes"):
        if key in cfg and cfg[key] is not None:
            raw[key] = cfg[key]
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, path)
    except OSError:
        pass
    return raw


def is_configured(cfg: dict) -> bool:
    """자동 업데이트 주소가 설정되어 있는지."""
    return bool((cfg or {}).get("repo_url") or (cfg or {}).get("manifest_url"))


def version_url(cfg: dict) -> str:
    """version.json 주소. manifest_url 이 있으면 그것, 없으면 repo_url 로 GitHub 기본 경로를 만든다."""
    cfg = cfg or {}
    manifest = str(cfg.get("manifest_url") or "").strip()
    if manifest:
        return manifest
    repo = str(cfg.get("repo_url") or "").strip().rstrip("/")
    if not repo:
        return ""
    if repo.endswith(".json"):
        return repo
    if repo.endswith("/releases/latest/download"):
        return repo + "/version.json"
    return repo + "/releases/latest/download/version.json"


def download_url_from(cfg: dict, manifest: dict) -> str:
    """manifest 의 download_url → 없으면 repo_url + 버전 태그로 만든다."""
    manifest = manifest or {}
    url = str(manifest.get("download_url") or manifest.get("url") or "").strip()
    if url:
        return url
    repo = str((cfg or {}).get("repo_url") or "").strip().rstrip("/")
    version = version_text(manifest.get("version") or "")
    asset = str((cfg or {}).get("asset_name") or DEFAULT_ASSET_NAME)
    if not repo or not version:
        return ""
    return f"{repo}/releases/download/v{version}/{asset}"


def installer_url_from(cfg: dict, manifest: dict) -> str:
    """v2.5.2 — 설치본(.exe) 업데이트 파일 주소.

    manifest 의 installer_url 이 있으면 그것을 먼저 쓰고, 없으면
    repo_url + /releases/download/v{version}/OrderAutoAccept_Setup.exe 로 만든다.
    """
    manifest = manifest or {}
    url = str(manifest.get("installer_url") or "").strip()
    if url:
        return url
    repo = str((cfg or {}).get("repo_url") or "").strip().rstrip("/")
    version = version_text(manifest.get("version") or "")
    if version[:1] in ("v", "V"):
        version = version[1:]
    if not repo or not version:
        return ""
    return f"{repo}/releases/download/v{version}/{INSTALLER_EXE_NAME}"


def status_url(cfg: dict | None = None) -> str:
    """v2.5.0 — status.json 주소.

    cfg.status_url 이 있으면 그것, 없으면 repo_url(GitHub) 의 main 브랜치로 만든다.
    예: https://github.com/Jay270101/order-auto-accept
        → https://raw.githubusercontent.com/Jay270101/order-auto-accept/main/status.json
    """
    cfg = cfg or {}
    explicit = str(cfg.get("status_url") or "").strip()
    if explicit:
        return explicit
    repo = str(cfg.get("repo_url") or "").strip().rstrip("/")
    match = re.match(r"^https?://github\.com/([^/]+)/([^/]+?)(?:\.git)?$", repo)
    if match:
        return (f"https://raw.githubusercontent.com/{match.group(1)}/{match.group(2)}/main/status.json")
    return DEFAULT_STATUS_URL


def _status_bool(value, default: bool = True) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return bool(value)
    text = str(value).strip().lower()
    if text in ("false", "0", "no", "n", "off"):
        return False
    if text in ("true", "1", "yes", "y", "on"):
        return True
    return default


def normalize_status(data: dict) -> dict:
    """status.json 원본 dict → 표준 dict (키가 없거나 이상해도 안전한 기본값)."""
    data = data if isinstance(data, dict) else {}
    return {
        "enabled": _status_bool(data.get("enabled", True), True),
        "min_version": str(data.get("min_version") or "").strip(),
        "notice_title": str(data.get("notice_title") or "").strip(),
        "notice_message": str(data.get("notice_message") or "").strip(),
        "contact_note": str(data.get("contact_note") or "").strip(),
    }


def fetch_status(url: str = DEFAULT_STATUS_URL, timeout: float = STATUS_TIMEOUT_SEC,
                 get_bytes=None) -> dict:
    """status.json 을 내려받아 dict 로 돌려준다. 실패하면 UpdateError."""
    if not url:
        raise UpdateError("status.json 주소가 비어 있습니다.")
    getter = get_bytes or http_get_bytes
    try:
        raw = getter(url, timeout)
    except urllib.error.HTTPError as exc:
        raise UpdateError(f"status.json 을 받지 못했습니다 (HTTP {exc.code}).")
    except (urllib.error.URLError, socket.timeout, TimeoutError, OSError) as exc:
        raise UpdateError(f"status.json 을 받지 못했습니다: {exc}")
    try:
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8-sig")
        data = json.loads(raw)
    except (ValueError, UnicodeDecodeError) as exc:
        raise UpdateError(f"status.json 형식이 올바르지 않습니다: {exc}")
    if not isinstance(data, dict):
        raise UpdateError("status.json 형식이 올바르지 않습니다.")
    return data


def check_remote_status(cfg: dict | None = None, local_version: str | None = None,
                        url: str | None = None, timeout: float = STATUS_TIMEOUT_SEC,
                        get_bytes=None) -> dict:
    """v2.5.0 — 원격 스위치·공지(status.json)를 확인한다.

    반환: {
      'ok': True/False, 'enabled': True/False, 'blocked': bool, 'min_version': str,
      'update_required': bool, 'notice_title': str, 'notice_message': str,
      'contact_note': str, 'message': str, 'url': str, 'local_version': str, 'status': dict
    }

    ★ 실패(네트워크 차단 · 404 · JSON 오류 · 타임아웃)해도 절대 앱을 막지 않는다:
      ok=False, enabled=True, blocked=False, update_required=False, 공지 없음.
    """
    cfg = cfg if cfg is not None else load_update_config()
    local = str(local_version or cfg.get("current_version") or FALLBACK_VERSION)
    target = url or status_url(cfg)
    result = {
        "ok": False, "enabled": True, "blocked": False, "min_version": "",
        "update_required": False, "notice_title": "", "notice_message": "",
        "contact_note": "", "message": "", "url": target, "local_version": local,
        "status": {},
    }
    try:
        raw = fetch_status(target, timeout=timeout, get_bytes=get_bytes)
    except UpdateError as exc:
        result["message"] = str(exc)
        return result
    status = normalize_status(raw)
    result["status"] = status
    result["ok"] = True
    result["enabled"] = status["enabled"]
    result["blocked"] = not status["enabled"]
    result["min_version"] = status["min_version"]
    result["notice_title"] = status["notice_title"]
    result["notice_message"] = status["notice_message"]
    result["contact_note"] = status["contact_note"]
    result["update_required"] = bool(status["min_version"]) and is_newer(status["min_version"], local)
    if result["blocked"]:
        result["message"] = status["notice_message"] or "공식 배포가 잠시 중단되었습니다."
    elif result["update_required"]:
        result["message"] = f"새 필수 업데이트가 있습니다. (필요 v{status['min_version']})"
    elif status["notice_message"]:
        result["message"] = status["notice_message"]
    return result


# ---------------------------------------------------------------------------
# 3) 네트워크 (테스트에서는 fetch/download 를 직접 주입)
# ---------------------------------------------------------------------------
def http_get_bytes(url: str, timeout: float = 20.0) -> bytes:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "*/*"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:  # noqa: S310 (https)
        return response.read()


def fetch_manifest(url: str, timeout: float = 20.0, get_bytes=None) -> dict:
    """version.json 을 내려받아 dict 로 돌려준다. 실패하면 UpdateError."""
    if not url:
        raise UpdateError("배포 저장소 주소가 비어 있습니다.")
    getter = get_bytes or http_get_bytes
    try:
        raw = getter(url, timeout)
    except urllib.error.HTTPError as exc:
        raise UpdateError(f"version.json 을 받지 못했습니다 (HTTP {exc.code}). 주소를 확인해 주세요.")
    except (urllib.error.URLError, socket.timeout, TimeoutError, OSError) as exc:
        raise UpdateError(f"인터넷에서 version.json 을 받지 못했습니다: {exc}")
    try:
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8-sig")
        data = json.loads(raw)
    except (ValueError, UnicodeDecodeError) as exc:
        raise UpdateError(f"version.json 형식이 올바르지 않습니다: {exc}")
    if not isinstance(data, dict) or not parse_version(data.get("version")):
        raise UpdateError("version.json 에 version 값이 없습니다.")
    return data


def download_to_temp(url: str, timeout: float = 60.0, get_bytes=None,
                     expected_sha256: str = "") -> Path:
    """업데이트 zip 을 임시 파일로 받는다. sha256 이 있으면 검사한다."""
    if not url:
        raise UpdateError("내려받을 파일 주소가 없습니다.")
    getter = get_bytes or http_get_bytes
    try:
        data = getter(url, timeout)
    except urllib.error.HTTPError as exc:
        raise UpdateError(f"업데이트 파일을 받지 못했습니다 (HTTP {exc.code}).")
    except (urllib.error.URLError, socket.timeout, TimeoutError, OSError) as exc:
        raise UpdateError(f"업데이트 파일을 받지 못했습니다: {exc}")
    if isinstance(data, str):
        data = data.encode("utf-8")
    if len(data) < 100:
        raise UpdateError("업데이트 파일이 너무 작습니다 (내려받기 실패로 보입니다).")
    if expected_sha256:
        actual = hashlib.sha256(data).hexdigest()
        if actual.lower() != str(expected_sha256).strip().lower():
            raise UpdateError("업데이트 파일이 손상되었습니다 (sha256 불일치).")
    handle = tempfile.NamedTemporaryFile(prefix="order_auto_accept_update_", suffix=".zip",
                                         delete=False)
    try:
        handle.write(data)
    finally:
        handle.close()
    return Path(handle.name)


# ---- v2.5.2: 설치본(.exe) 다운로드 · 실행 ---------------------------------------
def installer_temp_path(temp_dir=None) -> Path:
    """설치 파일을 저장할 자리 — %TEMP%\\order_auto_accept_update\\OrderAutoAccept_Setup.exe.

    temp_dir 를 주면 그 아래에 같은 구조로 만든다(테스트용).
    """
    base = Path(temp_dir) if temp_dir is not None else Path(tempfile.gettempdir())
    return base / INSTALLER_UPDATE_DIR_NAME / INSTALLER_EXE_NAME


def _verify_installer_bytes(data: bytes, expected_sha256: str = "") -> None:
    """설치 파일 내용 검사 — 최소 크기 · MZ 서명(PE 실행 파일) · sha256. 실패하면 UpdateError."""
    if len(data) < INSTALLER_MIN_BYTES:
        raise UpdateError("설치 파일 크기가 너무 작습니다 (내려받기 실패로 보입니다).")
    if data[:2] != b"MZ":
        raise UpdateError("설치 파일 형식이 올바르지 않습니다 (MZ 서명 없음).")
    if expected_sha256:
        actual = hashlib.sha256(data).hexdigest()
        if actual.lower() != str(expected_sha256).strip().lower():
            raise UpdateError("설치 파일이 손상되었습니다 (sha256 불일치).")


def download_installer_to_temp(url: str, timeout: float = 180.0, get_bytes=None,
                              expected_sha256: str = "", temp_dir=None) -> Path:
    """v2.5.2 — 새 설치 파일(OrderAutoAccept_Setup.exe)을 임시 폴더로 내려받는다.

    저장 위치: %TEMP%\\order_auto_accept_update\\OrderAutoAccept_Setup.exe
    검사: MZ 시그니처 · 최소 1MB · expected_sha256(있으면 일치). 하나라도 어긋나면
    받은 파일을 지우고 UpdateError 를 낸다.
    """
    if not url:
        raise UpdateError("내려받을 설치 파일 주소가 없습니다.")
    getter = get_bytes or http_get_bytes
    try:
        data = getter(url, timeout)
    except urllib.error.HTTPError as exc:
        raise UpdateError(f"설치 파일을 받지 못했습니다 (HTTP {exc.code}).")
    except (urllib.error.URLError, socket.timeout, TimeoutError, OSError) as exc:
        raise UpdateError(f"설치 파일을 받지 못했습니다: {exc}")
    if isinstance(data, str):
        data = data.encode("utf-8")
    target = installer_temp_path(temp_dir)
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            target.unlink()
        with open(target, "wb") as fh:
            fh.write(data)
    except OSError as exc:
        raise UpdateError(f"설치 파일을 저장하지 못했습니다: {exc}")
    try:
        _verify_installer_bytes(data, expected_sha256)
    except UpdateError:
        try:
            target.unlink()
        except OSError:
            pass
        raise
    return target


def launch_installer(installer_path: Path, silent: bool = True, popen=None,
                     is_windows=None) -> dict:
    """v2.5.2 — 내려받은 설치 파일(OrderAutoAccept_Setup.exe)을 실행한다.

    Windows: subprocess.Popen([exe, /SILENT, /CLOSEAPPLICATIONS, /RESTARTAPPLICATIONS], close_fds=True)
      · setup.iss 가 PrivilegesRequired=admin 이라 실행 파일 매니페스트는 asInvoker 이고,
        Inno Setup 로더가 스스로 UAC 창을 띄운다 → 사용자가 [예]만 누르면 조용히 설치된다.
      · 설치가 끝나면 setup.iss [Run] 의 Check: WizardSilent 줄이 프로그램을 다시 실행한다.
    비 Windows(개발·테스트 PC): 실제로 실행하지 않고 실행 인자만 돌려준다.
    popen 을 주입하면 실제 실행 없이 어떤 인자로 불렀는지 확인할 수 있다(테스트용).

    반환: {'ok': True, 'launched': bool, 'args': [...], 'pid': int|None, 'silent': bool, 'message': str}
    """
    path = Path(installer_path)
    args = [str(path)]
    if silent:
        args.extend(INSTALLER_SILENT_ARGS)
    if is_windows is None:
        is_windows = (os.name == "nt")
    if popen is None and is_windows and not path.is_file():
        raise UpdateError(f"설치 파일이 없습니다: {path}")
    if popen is None and not is_windows:
        return {"ok": True, "launched": False, "args": args, "pid": None,
                "silent": bool(silent),
                "message": "Windows 가 아니라 설치 파일을 실행하지 않고 실행 인자만 만들었습니다."}
    runner = popen or subprocess.Popen
    try:
        proc = runner(args, close_fds=True)
    except OSError as exc:
        raise UpdateError(f"설치 파일을 실행하지 못했습니다: {exc}")
    return {"ok": True, "launched": True, "args": args, "pid": getattr(proc, "pid", None),
            "silent": bool(silent), "message": "설치 파일을 실행했습니다."}


# ---------------------------------------------------------------------------
# 4) 확인
# ---------------------------------------------------------------------------
def check_for_update(cfg: dict | None = None, local_version: str | None = None,
                     get_bytes=None, timeout: float = 20.0) -> dict:
    """업데이트가 있는지 확인한다.

    반환: {
      'ok': True/False, 'available': bool, 'configured': bool, 'message': str,
      'local_version': str, 'remote_version': str, 'download_url': str, 'manifest': dict,
      'installer_url': str, 'installer_sha256': str, 'is_frozen': bool   # v2.5.2
    }
    주소가 비어 있으면 크래시 없이 configured=False, available=False 로 안내만 돌려준다.
    """
    cfg = cfg if cfg is not None else load_update_config()
    local = str(local_version or cfg.get("current_version") or FALLBACK_VERSION)
    result = {
        "ok": False, "available": False, "configured": is_configured(cfg),
        "message": "", "local_version": local, "remote_version": "",
        "download_url": "", "manifest": {},
        # v2.5.2 — 설치본(.exe) 자동 업데이트용 정보
        "installer_url": "", "installer_sha256": "",
        "is_frozen": bool(getattr(sys, "frozen", False)),
    }
    if not result["configured"]:
        result["message"] = (
            "아직 배포 저장소(GitHub) 주소가 설정되지 않았습니다.\n"
            "update_config.json 의 repo_url(또는 manifest_url)에 주소를 넣으면 "
            "이 버튼으로 새 버전을 확인할 수 있습니다."
        )
        return result
    url = version_url(cfg)
    try:
        manifest = fetch_manifest(url, timeout=timeout, get_bytes=get_bytes)
    except UpdateError as exc:
        result["message"] = str(exc)
        return result
    remote = version_text(manifest.get("version"))
    result["manifest"] = manifest
    result["remote_version"] = remote
    result["download_url"] = download_url_from(cfg, manifest)
    result["installer_url"] = installer_url_from(cfg, manifest)
    result["installer_sha256"] = str(manifest.get("installer_sha256") or "").strip()
    result["ok"] = True
    result["available"] = is_newer(remote, local)
    if result["available"]:
        result["message"] = f"새 버전 v{remote} 이 있습니다. (지금 v{local})"
    else:
        result["message"] = f"최신 버전입니다. (지금 v{local})"
    return result


# ---------------------------------------------------------------------------
# 5) 적용 (templates 일괄 덮어쓰기 + config/gui_state 보존 + 백업·롤백)
# ---------------------------------------------------------------------------
def _read_zip_names(zip_path: Path) -> list:
    try:
        with zipfile.ZipFile(zip_path) as zf:
            return [n for n in zf.namelist() if n and not n.endswith("/")]
    except (zipfile.BadZipFile, OSError) as exc:
        raise UpdateError(f"업데이트 압축 파일을 열지 못했습니다: {exc}")


def plan_update(zip_path: Path, base_dir: Path | None = None) -> dict:
    """이 zip 을 적용하면 무엇을 덮어쓰고 무엇을 보존하는지 미리 계산한다 (파일은 건드리지 않음)."""
    base = Path(base_dir) if base_dir is not None else BASE_DIR
    names = _read_zip_names(Path(zip_path))
    roots = sorted({n.split("/")[0] for n in names if n.strip()})
    missing = [name for name in REQUIRED_IN_ZIP if name not in roots]
    if missing:
        raise UpdateError("업데이트 파일에 필요한 파일이 없습니다: " + ", ".join(missing))
    replace = [n for n in roots if n not in PRESERVE_NAMES]
    preserve = [n for n in roots if n in PRESERVE_NAMES]
    return {
        "base_dir": str(base),
        "replace": sorted(replace),
        "preserve": sorted(preserve),
        "templates_in_package": TEMPLATES_DIR_NAME in roots,
        "file_count": len(names),
    }


def _backup(base_dir: Path, old_version: str, stamp: str | None = None) -> Path:
    """config.json · gui_state.json · update_config.json · templates\\ 를 백업 폴더로 복사."""
    stamp = stamp or time.strftime("%Y%m%d-%H%M%S")
    safe_version = re.sub(r"[^0-9A-Za-z._-]", "_", version_text(old_version) or "unknown")
    backup_dir = Path(base_dir) / "backup" / f"v{safe_version}_{stamp}"
    backup_dir.mkdir(parents=True, exist_ok=True)
    for name in ("config.json", "config.json.bak", "gui_state.json", "update_config.json"):
        src = Path(base_dir) / name
        if src.is_file():
            shutil.copy2(src, backup_dir / name)
    templates = Path(base_dir) / TEMPLATES_DIR_NAME
    if templates.is_dir():
        shutil.copytree(templates, backup_dir / TEMPLATES_DIR_NAME, dirs_exist_ok=True)
    return backup_dir


def _restore(backup_dir: Path, base_dir: Path, names=("config.json", "gui_state.json",
                                                      "update_config.json")) -> None:
    """백업 폴더에서 되돌린다 (롤백)."""
    backup_dir = Path(backup_dir)
    for name in names:
        src = backup_dir / name
        if src.is_file():
            try:
                shutil.copy2(src, Path(base_dir) / name)
            except OSError:
                pass
    src_templates = backup_dir / TEMPLATES_DIR_NAME
    if src_templates.is_dir():
        try:
            dst = Path(base_dir) / TEMPLATES_DIR_NAME
            if dst.is_dir():
                shutil.rmtree(dst, ignore_errors=True)
            shutil.copytree(src_templates, dst, dirs_exist_ok=True)
        except OSError:
            pass


def apply_update(zip_path: Path, base_dir: Path | None = None, new_version: str | None = None,
                 backup_stamp: str | None = None) -> dict:
    """업데이트 zip 을 설치 폴더에 적용한다.

    반환: {'ok': bool, 'message': str, 'backup_dir': str, 'replaced': [...], 'preserved': [...],
           'old_version': str, 'new_version': str, 'rolled_back': bool, 'restart_needed': bool}

    · templates\\ 는 zip 내용으로 통째로 교체(공식 버튼 사진 일괄 배포)
    · config.json · gui_state.json · update_config.json 은 그대로 보존
    · 실패하면 백업으로 롤백하고 rolled_back=True, 예외는 UpdateError 로 알린다.
    """
    base = Path(base_dir) if base_dir is not None else BASE_DIR
    zip_path = Path(zip_path)
    plan = plan_update(zip_path, base)
    cfg_before = load_update_config(base / "update_config.json")
    old_version = version_text(cfg_before.get("current_version") or FALLBACK_VERSION)
    backup_dir = _backup(base, old_version, stamp=backup_stamp)
    extract_dir = Path(tempfile.mkdtemp(prefix="order_auto_accept_extract_"))
    report = {
        "ok": False, "message": "", "backup_dir": str(backup_dir),
        "replaced": [], "preserved": list(plan["preserve"]),
        "old_version": old_version, "new_version": version_text(new_version or ""),
        "rolled_back": False, "restart_needed": True,
    }
    try:
        with zipfile.ZipFile(zip_path) as zf:
            zf.extractall(extract_dir)
        for name in plan["replace"]:
            src = extract_dir / name
            dst = base / name
            if not src.exists():
                continue
            if name == TEMPLATES_DIR_NAME and src.is_dir():
                # 공식 버튼 사진은 통째로 갈아 끼운다
                if dst.exists():
                    shutil.rmtree(dst)
                shutil.copytree(src, dst)
            elif src.is_dir():
                dst.mkdir(parents=True, exist_ok=True)
                shutil.copytree(src, dst, dirs_exist_ok=True)
            else:
                if dst.is_dir():
                    shutil.rmtree(dst)
                shutil.copy2(src, dst)
            report["replaced"].append(name)
        # 지금 설치된 버전을 update_config.json 에 적어 둔다
        if new_version:
            saved = load_update_config(base / "update_config.json")
            saved["current_version"] = version_text(new_version)
            save_update_config(saved, base / "update_config.json")
            report["new_version"] = version_text(new_version)
        report["ok"] = True
        report["message"] = "업데이트를 적용했습니다. 프로그램을 다시 시작하면 새 버전으로 뜹니다."
        return report
    except Exception as exc:  # zip 오류·권한 오류 등
        _restore(backup_dir, base)
        report["rolled_back"] = True
        report["ok"] = False
        report["message"] = (
            f"업데이트를 적용하지 못해 이전 상태로 되돌렸습니다: {exc}\n"
            f"백업 폴더: {backup_dir}"
        )
        if isinstance(exc, UpdateError):
            raise
        raise UpdateError(report["message"])
    finally:
        shutil.rmtree(extract_dir, ignore_errors=True)


def download_and_apply(cfg: dict | None = None, manifest: dict | None = None,
                       base_dir: Path | None = None, get_bytes=None,
                       timeout: float = 60.0) -> dict:
    """확인된 manifest 로 zip 을 받아 적용한다 (미니 창 버튼이 실제로 부르는 함수)."""
    cfg = cfg if cfg is not None else load_update_config()
    manifest = manifest or {}
    url = download_url_from(cfg, manifest)
    if not url:
        raise UpdateError("내려받을 업데이트 파일 주소를 만들지 못했습니다. update_config.json 을 확인해 주세요.")
    tmp = download_to_temp(url, timeout=timeout, get_bytes=get_bytes,
                           expected_sha256=str(manifest.get("sha256") or ""))
    try:
        return apply_update(tmp, base_dir=base_dir,
                            new_version=version_text(manifest.get("version") or ""))
    finally:
        try:
            tmp.unlink()
        except OSError:
            pass


# ---------------------------------------------------------------------------
# 6) 콘솔 실행 (배포 관리자용: python updater.py check)
# ---------------------------------------------------------------------------
def main(argv=None) -> int:
    argv = list(argv if argv is not None else __import__("sys").argv[1:])
    cfg = load_update_config()
    if not argv or argv[0] in ("check", "--check"):
        result = check_for_update(cfg)
        print(result["message"])
        if result["available"]:
            print(f"내려받기: {result['download_url']}")
            if result.get("installer_url"):
                print(f"설치 파일: {result['installer_url']}")
        return 0 if result["ok"] else 1
    if argv[0] in ("status", "--status"):
        result = check_remote_status(cfg)
        print(result["message"] or ("정상 운영 중" if result["ok"] else "status.json 확인 실패 — 앱은 정상 실행"))
        return 0 if result["ok"] else 1
    if argv[0] in ("apply", "--apply") and len(argv) > 1:
        report = apply_update(Path(argv[1]), new_version=(argv[2] if len(argv) > 2 else None))
        print(report["message"])
        return 0 if report["ok"] else 1
    print("사용법: python updater.py [check | status | apply <zip파일> [새버전]]")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
