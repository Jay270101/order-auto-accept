#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GitHub Actions 릴리즈 산출물 생성 스크립트.

만드는 것:
  1) delivery-auto-accept-v2.zip  — 슬림 배포본
       · 실행 파일은 `주문자동수락.bat` 하나만
       · v2.5.4 프로그램 파일 + 공식 버튼 사진 5장(templates/) + [?] 캡처 안내 그림(assets/capture-guide.png)
  2) version.json                 — 프로그램 [업데이트 확인] 이 읽는 버전 안내표
       · download_url/sha256 (zip) 에 더해 v2.5.2 부터 installer_url · installer_sha256 (설치본 .exe) 도 넣는다
  3) release_body.md              — GitHub Release 본문

사용 예 (저장소 루트에서):
  python .github/scripts/build_release_assets.py --tag v2.5.4 --out release
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import zipfile
from pathlib import Path

REPO_URL = "https://github.com/Jay270101/order-auto-accept"
ZIP_NAME = "delivery-auto-accept-v2.zip"
#: 설치 파일 이름 — GitHub Releases 는 한글 파일명을 보존하지 못하므로 ASCII 로 통일한다.
#: (설치 후 프로그램 이름·바탕화면 아이콘·제어판 표시 이름은 한글 `주문자동수락` 그대로)
EXE_NAME = "OrderAutoAccept_Setup.exe"

#: 슬림 배포본에 담는 파일 목록 (저장소 루트 기준 상대 경로)
ZIP_FILES = [
    "주문자동수락.bat",
    "gui.pyw",
    "main.py",
    "capture_button.py",
    "updater.py",
    "config.json",
    "update_config.json",
    "requirements.txt",
    "assets/order_auto_accept.ico",
    "assets/order_auto_accept.png",
    # v2.5.4: [?] 캡처 안내 창이 보여 주는 그림
    "assets/capture-guide.png",
    "templates/baemin/accept.png",
    "templates/baemin/accept2.png",
    "templates/coupang/accept.png",
    "templates/ddangyo/accept.png",
    "templates/yogiyo/accept.png",
    "templates/baemin/여기에_버튼이미지_저장.txt",
    "templates/coupang/여기에_버튼이미지_저장.txt",
    "templates/ddangyo/여기에_버튼이미지_저장.txt",
    "templates/yogiyo/여기에_버튼이미지_저장.txt",
]

#: 공식 버튼 사진 5장 — 원본 크기(바이트)까지 그대로인지 확인
TEMPLATE_PNGS = {
    "templates/baemin/accept.png": 1669,
    "templates/baemin/accept2.png": 2210,
    "templates/coupang/accept.png": 984,
    "templates/ddangyo/accept.png": 1207,
    "templates/yogiyo/accept.png": 1352,
}

#: 버전별 짧은 변경 요약 (version.json notes · Release 본문 머리말)
VERSION_NOTES = {
    "2.5.1": "자기 영역 무시(마스킹) 완전 제거 · 배포판 실전 모드 기본값 · 업데이트 안내 아이콘 개선",
    "2.5.2": "설치본(.exe) 원클릭 자동 업데이트 — [업데이트 확인] 한 번으로 새 설치 파일 자동 다운로드 · 자동 설치 · 자동 재실행",
    "2.5.3": "미니 위젯 기본 자리를 화면 왼쪽 아래로 — 항상 위를 유지하면서 배민 신규주문 팝업(오른쪽 아래)을 가리지 않게",
    "2.5.4": "설정 편의 기능 3가지 정리(항상 적용) · [버튼 사진 추가/변경] 옆 [?] 버튼으로 캡처 안내 창 보기 · 원터치 프리셋 3종 일치율 상향",
}

RELEASE_BODY = """# 주문자동수락 {tag}

배민 · 쿠팡이츠 · 요기요 · 땡겨요 주문 팝업의 **[주문 수락]** 버튼을 자동으로 눌러 주는 Windows 전용 무료 프로그램입니다.

- 공식 홈페이지: https://jay270101.github.io/order-auto-accept/
- 설치 파일: `{exe_name}`

## {tag} 주요 변경 사항

{changes}

## 설치 방법

1. 아래 **Assets** 에서 **`{exe_name}`** 를 내려받아 실행합니다.
2. 처음 실행 시 **“Windows의 PC 보호”** 창이 뜨면 **[추가 정보] → [실행]** 을 눌러 주세요. (무료로 만든 프로그램이라 아직 코드 서명이 없어 뜨는 안내입니다)
3. 설치가 끝나면 바탕화면의 **주문자동수락** 아이콘으로 실행합니다.
4. 설치 후 프로그램 이름·바탕화면 아이콘·제어판 표시 이름은 한글 **주문자동수락** 그대로입니다.
5. 설정과 버튼 사진은 `%APPDATA%\\주문자동수락` 에 보관되어, 업데이트해도 유지됩니다.

## 주요 기능

- 배민 · 쿠팡이츠 · 요기요 · 땡겨요 4개 배달앱 주문 수락 자동 감지
- 원터치 프리셋 3종 — 🔥 바쁜 매장 / ⚖️ 기본 권장 / 🛡️ 안정형
- 바탕화면 미니 위젯 · 5분 미사용 자동 잠금 · 원클릭 업데이트
- 테스트 모드 / 실전 모드 · `F9` 일시정지 · `F10` 종료 · 긴급 정지

## 기존 사용자 업데이트 방법

- 프로그램 상단 **[업데이트 확인]** → **[예]** → 새 `{exe_name}` 를 자동으로 내려받아 설치하고, 설치가 끝나면 프로그램이 저절로 다시 켜집니다. (v2.5.2 이상 · Windows 가 관리자 권한을 물으면 **[예]**)
- 또는 기존 설치 위에 새 `{exe_name}` 를 실행해 덮어 설치 (설정 · 버튼 사진 유지)

## 주의 사항

- **보조 프로그램이며 최종 주문 확인 책임은 각 매장에 있습니다.**
- 제작: Jay27.01.01 · 무단 재배포 금지
"""


def resolve_tag(args: argparse.Namespace) -> str:
    tag = (args.tag or "").strip()
    if not tag:
        tag = (os.environ.get("TAG_INPUT") or "").strip()
    if not tag and (os.environ.get("REF_TYPE") or "") == "tag":
        tag = (os.environ.get("REF_NAME") or "").strip()
    if not tag:
        cfg = json.loads(Path("update_config.json").read_text(encoding="utf-8"))
        tag = "v" + str(cfg.get("current_version", "")).strip()
    return tag


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="", help="릴리스 태그 (예: v2.5.4)")
    ap.add_argument("--out", default="release", help="산출물 폴더")
    ap.add_argument("--exe", default=str(Path("installer") / "dist" / EXE_NAME), help="빌드된 설치 파일 경로")
    args = ap.parse_args()

    root = Path(__file__).resolve().parents[2]
    os.chdir(root)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    tag = resolve_tag(args)
    if not tag or not tag.startswith("v") or not all(c.isdigit() or c == "." for c in tag[1:]):
        print(f"잘못된 릴리스 태그: {tag!r}", file=sys.stderr)
        return 1
    version = tag[1:]

    # 버전 일치 확인 — update_config.json · setup.iss 와 태그가 같은지
    ucfg = json.loads(Path("update_config.json").read_text(encoding="utf-8"))
    if str(ucfg.get("current_version")) != version:
        print(f"update_config.json current_version={ucfg.get('current_version')!r} 가 태그 {tag} 와 다릅니다", file=sys.stderr)
        return 1
    iss = Path("installer/setup.iss").read_text(encoding="utf-8-sig")
    if f'#define MyAppVersion "{version}"' not in iss:
        print(f"setup.iss MyAppVersion 이 {version} 이 아닙니다", file=sys.stderr)
        return 1
    if "OutputBaseFilename=OrderAutoAccept_Setup" not in iss:
        print("setup.iss OutputBaseFilename 이 OrderAutoAccept_Setup 이 아닙니다", file=sys.stderr)
        return 1
    # v2.5.2: .exe 자동 업데이트 — 설치가 앱을 닫고, /SILENT 설치 뒤 [Run] 이 앱을 다시 켜야 한다
    for needle in ("CloseApplications=yes", "RestartApplications=yes", "Check: WizardSilent"):
        if needle not in iss:
            print(f"setup.iss 에 {needle} 가 없습니다 (자동 업데이트에 필요)", file=sys.stderr)
            return 1
    gui_head = Path("gui.pyw").read_text(encoding="utf-8")
    if f'APP_VERSION = "{version}"' not in gui_head:
        print(f"gui.pyw APP_VERSION 이 {version} 이 아닙니다", file=sys.stderr)
        return 1

    # 파일 목록 확인
    missing = [rel for rel in ZIP_FILES if not (root / rel).is_file()]
    if missing:
        print("배포 zip 에 넣을 파일이 없습니다:", missing, file=sys.stderr)
        return 1
    for rel, expected_size in TEMPLATE_PNGS.items():
        size = (root / rel).stat().st_size
        if size != expected_size:
            print(f"버튼 사진 크기 불일치: {rel} {size} != {expected_size}", file=sys.stderr)
            return 1

    # ---- 1) 슬림 zip ----
    zip_path = out_dir / ZIP_NAME
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in ZIP_FILES:
            data = (root / rel).read_bytes()
            if rel == "주문자동수락.bat":
                # bat 은 항상 CRLF 전용
                text = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
                data = text.replace("\n", "\r\n").encode("utf-8")
                for must in ("gui.pyw", "pip install -r requirements.txt", "chcp 65001"):
                    if must not in text:
                        print(f"주문자동수락.bat 에 필요한 줄이 없습니다: {must}", file=sys.stderr)
                        return 1
            zi = zipfile.ZipInfo(rel, date_time=(2025, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            zf.writestr(zi, data, compresslevel=9)

    with zipfile.ZipFile(zip_path) as zf:
        bad = zf.testzip()
        if bad is not None:
            print("zip CRC 오류:", bad, file=sys.stderr)
            return 1
        names = zf.namelist()
        if names != ZIP_FILES:
            print("zip 파일 목록이 다릅니다:", set(names) ^ set(ZIP_FILES), file=sys.stderr)
            return 1
        for rel in ZIP_FILES:
            if rel == "주문자동수락.bat":
                raw = zf.read(rel)
                if b"\r\n" not in raw or b"\n" in raw.replace(b"\r\n", b""):
                    print("주문자동수락.bat 줄바꿈이 CRLF 전용이 아닙니다", file=sys.stderr)
                    return 1
            elif zf.read(rel) != (root / rel).read_bytes():
                print("zip 내용 불일치:", rel, file=sys.stderr)
                return 1

    zip_bytes = zip_path.read_bytes()
    sha256 = hashlib.sha256(zip_bytes).hexdigest()

    # ---- 2) 설치 파일 복사 (+ sha256 — version.json 의 installer_sha256 에 쓴다) ----
    exe_src = Path(args.exe)
    if not exe_src.is_file():
        print(f"설치 파일이 없습니다: {exe_src}", file=sys.stderr)
        return 1
    exe_dst = out_dir / EXE_NAME
    exe_dst.write_bytes(exe_src.read_bytes())
    exe_bytes = exe_dst.read_bytes()
    exe_sha = hashlib.sha256(exe_bytes).hexdigest()

    # ---- 3) version.json ----
    notes = f"주문자동수락 {tag} 공식 배포 버전 (제작: Jay27.01.01)"
    if version in VERSION_NOTES:
        notes += " — " + VERSION_NOTES[version]
    version_json = {
        "version": version,
        "download_url": f"{REPO_URL}/releases/download/{tag}/{ZIP_NAME}",
        "sha256": sha256,
        # v2.5.2: 설치본(.exe) 자동 업데이트 — 설치본 프로그램이 이 두 값으로 새 설치 파일을 받고 검증한다
        "installer_url": f"{REPO_URL}/releases/download/{tag}/{EXE_NAME}",
        "installer_sha256": exe_sha,
        "notes": notes,
    }
    (out_dir / "version.json").write_text(
        json.dumps(version_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # ---- 4) Release 본문 ----
    changes = "- " + VERSION_NOTES.get(version, "정식 배포 버전입니다.")
    body = RELEASE_BODY.format(tag=tag, exe_name=EXE_NAME, changes=changes)
    (out_dir / "release_body.md").write_text(body, encoding="utf-8")

    print(f"tag={tag}")
    print(f"zip: {zip_path}  size={len(zip_bytes):,} bytes  sha256={sha256}")
    print(f"exe: {exe_dst}  size={len(exe_bytes):,} bytes  sha256={exe_sha}")
    print(f"version.json: {out_dir / 'version.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
