#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""주문자동수락 v2.5.4 — 미니 앱 창 (배민 · 쿠팡이츠 · 요기요 · 땡겨요)

같은 폴더의 main.py(감시 규칙)·capture_button.py(버튼 캡처)·updater.py(자동 업데이트)·
templates\\ 폴더와 함께 동작하는 미니 앱 창입니다. 검은 콘솔 창 없이 작은 창에서
  · 시작/일시정지, 테스트/실전 전환, 앱별 ON/OFF
  · 초기 클릭 대기(기본 2.5초) · 감시 주기 · 쿨타임 슬라이더
  · 앱별 일치율(confidence) 슬라이더
  · UI 배율 5단계(100/125/150/175/200%) 가로 슬라이더
  · 클릭 후 마우스 원위치, 항상 위 고정
  · 바탕화면 아이콘 만들기 / 컴퓨터 시작 시 자동 실행 (Windows 바로가기)
  · 최근 기록(창을 키우면 그만큼 더 보임 · 스크롤 · 최신 자동 추적)
  · 설정 열기/접기 (기본은 접힘 — 평상시에는 핵심만 보이게)
  · 업데이트 확인 (GitHub Releases)
을 할 수 있습니다.

v2 변경점
  · 버튼을 처음 본 뒤 initial_click_delay_sec 만큼 기다렸다가 화면을 한 번 더 확인해서,
    같은 자리에 버튼이 그대로 있을 때만 클릭합니다.
  · 화면 캡처에서 이 미니 창 자신의 영역을 마스킹(제외)합니다.
  · 파란색을 쓰지 않습니다 (배민 수락 버튼 오인식 방지).
    에메랄드=실전/실행, 앰버=테스트/대기, 코랄=중지/위험, 차콜/슬레이트=배경·중립.
  · 미니 창·바로가기 이름·아이콘을 모두 "주문자동수락" 으로 통일했습니다.

v2.1 변경점
  · 설정 열기/접기: 슬라이더·일치율·편의 기능 카드를 접어 두고, 필요할 때만 펼칩니다.
  · UI 배율 5단계(100/125/150/175/200%): 글꼴·여백·버튼·창 폭이 배율에 맞춰 함께 커집니다.
    (gui_state.json 의 ui_scale_pct 에 저장)
  · 최근 기록은 고정 4줄이 아니라 창 높이에 따라 늘고 줄어드는 Text 위젯입니다.
  · 창의 마지막 위치·크기를 기억해 다음 실행(컴퓨터를 꺼다 켜도) 때 그 자리에 뜨고,
    화면 밖 좌표가 되면 화면 안으로 보정합니다.
  · 헤더의 [업데이트 확인] 버튼으로 새 버전을 받아 적용합니다(templates 일괄 갱신,
    config.json·gui_state.json 보존).

v2.1.1 변경점 — 감시 중 화면 잠금(오조작 방지)
  · 감시(실행) 중일 때 미니 창 컨트롤을 잠가 마우스로 잘못 누르는 일을 막습니다.
    ("감시 중 자동 화면 잠금" 토글, 기본 ON · gui_state.json 의 auto_lock_on_run 에 저장)
  · 감시를 시작하면 자동으로 잠기고, 일시정지(F9)·긴급 중단(FAILSAFE)이면 자동 잠금은 풀립니다.
    (직접 [🔓 잠금] 으로 잠근 경우에는 일시정지해도 그대로 유지)
  · 헤더의 [🔓 잠금] / [🔒 잠금 해제] 버튼(항상 클릭 가능) 하나만 잠금을 켜고 끕니다.
    잠금 중에는 시작/일시정지·모드·앱 ON/OFF·캡처·새로고침·초기화·업데이트 확인·설정·
    슬라이더·편의 토글이 잠기고, 테마·창 이동·크기 조절·X 닫기·F9/F10 은 그대로 됩니다.
  · 잠금 중에는 상태 카드와 최근 기록에 "🔒 화면 잠금됨 (오조작 방지)" 를 표시합니다.

v2.2.0 변경점 — 바탕화면 미니 위젯 · 작업표시줄 아이콘 고정
  · 메인 창을 최소화(—)하거나 헤더의 [위젯] 버튼을 누르면, 메인 창은 숨고 바탕화면
    작업표시줄 위에 작은 카드형 위젯(기본 128x74)만 떠 있습니다.
      · 맨 위: 깜빡이는 상태등 + 상태 글자 (감시 중 에메랄드 / 테스트 앰버 / 일시정지 그레이)
        + 잠금 중이면 작은 [잠금] 표시
      · 가운데: 오늘 자동 접수 건수 (예: 오늘 3건)
      · 맨 아래: 앱별 오늘 건수 (배0 쿠0 요0 땡0) — 날짜가 바뀌면 자동 0
  · 위젯을 끌면 원하는 자리에 옮길 수 있고 마지막 위치(widget_x, widget_y)를 기억합니다.
    짧게 클릭(또는 더블클릭)하면 위젯이 숨고 메인 창이 다시 나타납니다.
  · 위젯 모드에서도 감시·자동클릭·F9/F10/(0,0) FAILSAFE 는 그대로 동작하고,
    화면 캡처에서 보이는 창(메인 창 또는 위젯) 영역만 마스킹합니다.
  · Windows 작업표시줄에 pythonw 기본 뱀 아이콘 대신 앱 아이콘이 뜨도록
    SetCurrentProcessExplicitAppUserModelID 를 창을 만들기 전에 설정하고,
    메인 창·위젯 창 모두 iconbitmap + iconphoto 를 함께 적용합니다
    (한글 경로에서 iconbitmap 이 실패하지 않도록 아이콘을 영문 경로에 한 번 복사).

v2.3.0 변경점 — 상단 정리(겹침 없음) · 배달앱 감시는 설정 안으로 · 다크/일반 모드 버튼
  · 헤더는 이제 아이콘 · 주문자동수락 · v2.3.0 뿐입니다. 버튼을 하나도 두지 않아
    어떤 UI 배율(100~200%)에서도 글자가 겹치거나 잘리지 않습니다.
  · 헤더 바로 아래 2줄에 [위젯] · [🔓 잠금] 두 버튼만 50:50 같은 폭(grid uniform)으로
    큼직하게 놓았습니다. 잠금 중에도 이 두 버튼은 누를 수 있습니다.
  · 배달앱 감시 카드(4사 ON/OFF · 장수 · 새로고침 · 버튼 사진 추가/변경)는 [설정 열기] 안으로
    옮겼습니다. 평상시(설정 접힘) 화면에는 보이지 않아 최근 기록이 훨씬 길게 보입니다.
  · [설정 열기] 안 순서: 배달앱 감시 → 화면 테마(다크 모드 | 일반 모드) → UI 배율 →
    공통 시간 → 앱별 일치율 → 편의 기능 → 업데이트 확인. [업데이트 확인]은 헤더에서 여기로 이동.
  · 화면 테마: [설정 열기] 안의 [다크 모드] | [일반 모드] 버튼을 누르면 바로 바뀌고 저장됩니다.
    (이전에는 헤더의 ☀/☾ 작은 버튼이었습니다)
  · 최근 기록 기본 줄 수를 5줄 → 10줄로 늘렸습니다.

v2.3.1 변경점 — 배율 위치 튐·창 크기 고정 · 상단 고정 스크롤 · 설정 순서 정리
  · UI 배율을 바꿔도 창 위치가 아래로 밀리지 않습니다. Windows Tk 의 winfo_rootx/rooty 는
    타이틀바 안쪽(클라이언트 영역) 좌표라 geometry() 의 +x+y 로 그대로 넘기면 배율을 바꿀
    때마다 타이틀바 높이(~31px)만큼 아래로 내려갔습니다. 이제 geometry() 와 같은 좌표계의
    창 좌상단 (x, y) 를 그대로 유지합니다 (타이틀바 보정 누적 없음).
  · UI 배율을 키웠다가 되돌리면 창 폭·높이도 정확히 그 배율의 목표 크기로 돌아옵니다.
    (minsize 도 새 배율에 맞춰 먼저 내려서 줄어드는 것이 막히지 않습니다)
  · 헤더 · [위젯][잠금] · 상태 카드 · [설정 열기/접기] 는 고정 프레임이라 스크롤해도
    항상 맨 위에 그대로 보입니다. Canvas+Scrollbar 는 [설정] 펼친 내용에만 적용되고,
    마우스 휠도 설정 영역 위에 있을 때만 설정 내용을 움직입니다.
  · 설정 펼침 순서를 자주 쓰는 순서로 바꿨습니다:
    화면 설정(UI 배율) → 화면 테마 → 자동 클릭 설정 → 앱별 일치율 → 편의 기능 →
    업데이트 확인 → 배달앱 감시(맨 밑).

v2.3.2 변경점 — 오른쪽 기준 고정 · 러닝타임 · 헤더 업데이트 확인 · 잠금 시 설정 접힘
  · 창이 화면 오른쪽 절반에 있으면 [UI 배율]·[설정 열기/접기] 로 크기가 바뀔 때
    오른쪽 가장자리를 고정한 채 왼쪽으로만 커지고 줄어듭니다. 왼쪽 절반이면 왼쪽 기준.
  · 상태 배지의 색 점과 글자 사이를 시원하게 띄웠습니다 (px(7) 기준, 배율 비례).
  · 감시 중/테스트 배지 옆에 러닝타임 (0H 05M) · (1H 36M) 형식을 15초마다 갱신해 보여 줍니다.
    일시정지하면 숨기고, 다시 감시를 시작하면 0부터 다시 잽니다.
  · 헤더 오른쪽에 [업데이트 확인] 버튼과 그 밑에 상태 문구(현재 최신 버전입니다 /
    업데이트가 필요합니다 / 확인 중... / 확인 실패 / 업데이트 주소 미설정)를 둡니다.
    실행 1.5초 뒤 조용히 1회 자동 확인하며, [설정] 안의 업데이트 카드는 없앴습니다.
  · 잠금(수동 [잠금]·감시 시작 자동 잠금)이 걸리면 [설정] 이 펼쳐져 있을 때 자동으로
    설정을 접고 창을 접힌 크기로 줄입니다.
  · 잠금 중에도 최근 기록 [▲][▼] 줄 수 버튼은 잠기지 않고 그대로 동작합니다.
    (1줄이면 ▲, 최대 줄 수면 ▼ 만 범위 때문에 꺼짐)
  · [위젯] 버튼 글자를 [위젯(최소화)] 로 바꿨습니다 (모든 배율에서 50:50 칸에 들어감).
  · 175% 1줄에서 최근 기록 글씨 아랫부분이 잘리던 것 보정 (LOG_CARD_CHROME_PX ·
    log_line_height_for 여유 확대).
  · 설정 카드 안 설명·힌트 라벨에 wraplength·justify="left" 를 적용해 어떤 배율에서도
    오른쪽이 잘리지 않고 자연스럽게 줄바꿈됩니다.

v2.4.0 변경점 — 원터치 프리셋 · 자기 영역 무시 개선 · 테스트 모드 이동 · 자동 잠금
  · 자기 영역 무시(exclude_rects) 개선: always_on_top=True 일 때만 메인 창 영역을 감시에서
    제외(마스킹)합니다. always_on_top=False 이면 배달앱 팝업이 메인 창 앞에 떠도 보이므로
    메인 창 영역을 마스킹하지 않습니다. 미니 위젯은 항상 -topmost 이므로 위젯 영역만 마스킹.
  · 메인 상태·제어 카드 개편: 큰 [일시정지/감시 시작] 버튼 바로 아래에 원터치 프리셋 3종
    (🔥 바쁜 매장 · ⚖️ 기본 권장 · 🛡️ 안정형)을 50:50:50 균등(grid uniform="preset")으로
    놓았습니다. 현재 설정과 일치하는 프리셋은 강조색으로 표시되고, 누르면 config.json 에
    바로 저장 + 슬라이더에 반영됩니다. (잠금 중에는 비활성)
  · [테스트 모드] | [실전 모드] 버튼은 [설정 열기] 안 [자동 클릭 설정] 카드 맨 위로 옮겼습니다.
    평소 실수로 테스트 모드가 되는 사고를 막습니다. 테스트 모드이면 메인 배지가
    '🟠 테스트 중'(앰버)으로 확실히 표시됩니다.
  · 슬라이더 범위를 현실적으로 줄였습니다: 초기 클릭 대기 0.5~5.0초 · 감시 주기 0.5~5.0초 ·
    쿨타임 1.0~10.0초 (0.5초 단위). 기존 config.json 에 범위 밖 값이 있으면 로드할 때 안전하게
    클램프합니다.
  · 시간 설정 3종 아래에 쉬운 한 줄 설명을 넣었습니다 (wraplength 적용).
  · 배율별 최근 기록 기본/최대 줄 수 표 LOG_LINES_BY_SCALE = {100: (4,12), 125: (2,4),
    150: (1,2), 175: (1,2), 200: (1,1)}. UI 배율을 바꾸면 해당 배율의 기본 줄 수로 맞추고,
    기존 줄이 새 최대치를 넘으면 최대치로 클램프합니다. ▲/▼ 는 1줄 ~ 최대 줄 수(화면 한도).
  · 최근 기록 줄 단위 스냅 스크롤(_snap_log_scroll): 스크롤바·마우스 휠·드래그 후 항상
    온전한 한 줄 경계에 정렬합니다. 새 기록이 오면 항상 맨 밑(see("end")) 유지.
  · 러닝타임 누적: 실전 모드 + 감시 중일 때만 시간이 흐릅니다. 일시정지·테스트 모드로
    바꾸면 _run_elapsed_accum 에 저장하고 멈춘 시간 그대로 표시. 다시 실전 감시를 재개하면
    이어서 흐르고, 프로그램을 껐다 켰을 때만 0H 00M 으로 초기화됩니다.
  · 자동 잠금 보강: Windows GetLastInputInfo 로 5분(AUTO_LOCK_IDLE_SEC=300) 이상 사람 입력이
    없으면 위젯 모드 여부와 무관하게 자동으로 잠급니다 (우리 자동 클릭 시각은 사람 움직임으로
    치지 않음!). [위젯(최소화)] 로 위젯 모드에 들어갈 때도 자동 잠금됩니다.
  · 편의 기능에 '시작 시 바로 위젯(최소화) 모드로' 토글(start_in_widget_mode, 기본 False) 추가.

v2.4.1 변경점 — 최근 기록 줄 수 동적 확장 · 배율 변경 후 최신 고정 · 프리셋 기억·색 구분
  · 최근 기록의 인위적 배율별 최대 줄 수 제한(LOG_LINES_BY_SCALE 의 1/2줄 상한)을 없앴습니다.
    이제 최대 줄 수는 실제 남은 화면 높이로 계산합니다(_max_fit_log_lines): 화면 높이에서
    작업표시줄 자리 · 고정 상단(헤더/버튼/상태 카드/설정 열기) · 최근 기록 카드 머리글을
    빼고, 설정이 열려 있으면 설정 영역 높이까지 뺀 나머지를 줄 높이로 나눈 값입니다.
    → 200% 배율에서도 설정을 닫으면 4줄·8줄 등 화면에 닿는 만큼 넉넉하게 볼 수 있습니다.
  · 최근 기록 ▲/▼ 는 다시 단계 방식 LOG_LINE_STEPS = (1, 4, 8, 12, 16, 20).
    기본 4줄(DEFAULT_LOG_LINES) · 상한은 화면에 들어가는 마지막 단계까지.
    사용자가 고른 단계는 preferred_log_lines(gui_state.json 의 log_visible_lines)에 저장.
    설정을 열어 창이 화면을 넘칠 때만 실제 화면에 들어오는 줄 수로 잠깐 클램프하고,
    설정을 다시 닫으면 원래 골라 둔 단계로 그대로 복원됩니다.
  · UI 배율을 바꾼 직후에는 최근 기록을 항상 맨 밑(최신)으로 고정합니다
    (see("end") + yview_moveto(1.0) 를 즉시, 그리고 after_idle 뒤 한 번 더).
  · 원터치 프리셋 선택을 기억합니다: gui_state.json 의 last_preset 에 마지막으로 누른
    프리셋(busy/basic/stable)을 저장하고, 슬라이더를 직접 움직이면 즉시 None 으로 해제합니다.
    버튼 불은 지금 config.json 값이 그 프리셋과 일치할 때만 켜집니다(첫 실행에 강제 적용 없음).
    세 프리셋 모두 4개 앱 일치율까지 봅니다 (바쁜 매장 0.80 · 기본 권장 0.85 · 안정형 0.90).
  · 프리셋 3버튼 활성 색을 서로 다르게 구분했습니다(다크·라이트 공통 · 흰 글씨):
    🔥 바쁜 매장 = 주황 #EA580C(hover #C2410C) · ⚖️ 기본 권장 = 골드 #D97706(hover #B45309) ·
    🛡️ 안정형 = 보라 #7C3AED(hover #6D28D9). 비활성 버튼은 차분한 기본 표면색.

v2.4.2 변경점 — [위젯(최소화)] 먹통 버그 수정 · 잠금 중 글씨 가독성 · 라이트 모드 대비 개선
  · UI 배율 변경 · 설정 열기/접기 · 테마 변경처럼 화면을 다시 그릴 때(_build_ui),
    위젯 Toplevel 을 '같은 객체(is)' 로만 비교해 놓아서, Tk 가 다른 래퍼 객체로 돌려주면
    위젯 창이 함께 파괴돼 [위젯(최소화)] 가 죽은 창을 부르며 먹통이 되던 버그를 고쳤습니다.
    이제 위젯 창은 객체 비교 + 경로 문자열(str) 비교 둘 다로 지키고, 파괴됐으면
    _ensure_widget() 이 winfo_exists() 로 감지해 새로 만듭니다.
  · enter_widget_mode(): widget_mode 가 True 인데 위젯 창이 죽었거나 보이지 않는
    '먹통 상태'면 자동으로 복구해 다시 열고, 표시 실패 시에는 메인 창을 되돌린 뒤
    조용히 삼키지 않고 로그(error)를 남깁니다.
  · 잠금 중 비활성 버튼 글씨 가독성: 진한 색 버튼(일시정지 초록 · 바쁜 매장 주황 ·
    기본 권장 골드 · 안정형 보라) 위에는 밝은 흰/연아이보리, 흰/연회색 표면 위에는
    진한 회색으로 버튼 배경에 맞춰 disabledforeground 를 고릅니다(disabled_text_color).
  · 라이트 모드 회색 글씨 계열을 진한 진회색으로 조정(text_dim #3B3835 ·
    text_faint #52504C · log_info #52504C) — 흰 배경에서도 또렷하게 읽힙니다.
    다크 모드 색과 파란색 미사용 규칙은 그대로입니다.

v2.5.0 변경점 — 제작자 표기 · 원격 스위치·공지 · Windows 표준 설치 경로 · 설치파일 키트
  · 창 맨 아래(최근 기록 카드 바로 아래)에 작고 깔끔한 제작자 표기를 넣었습니다:
    "제작: Jay27.01.01 · 무단 재배포 금지" (CREATOR_LABEL · 다크/라이트 모두 text_faint ·
    wraplength 로 100~200% 어떤 배율에서도 한 줄 또는 자연 줄바꿈 · 창을 다시 그려도 유지).
  · 원격 스위치·공지(status.json): 앱 실행 1.5초 뒤 백그라운드 스레드로
    https://raw.githubusercontent.com/Jay270101/order-auto-accept/main/status.json 을 조용히 확인합니다.
      - enabled=false → 안내 팝업 + 감시 자동 일시정지 + 메인 [시작] 버튼 비활성 (원격 종료 스위치)
      - enabled=true 이고 notice_message 가 있으면 실행 중 1회 공지 팝업 (감시는 정상)
      - min_version 이 현재 버전보다 높으면 "새 필수 업데이트가 있습니다" 안내
      - 네트워크 차단 · 404 · JSON 오류 · 타임아웃(4초) → 아무것도 막지 않고 조용히 정상 실행
  · Windows 표준 설치 경로 호환(paths 헬퍼 · AppPaths ↔ resolve_paths):
      - PyInstaller(frozen) 실행이거나 설치 폴더가 Program Files·쓰기 불가 폴더면
        사용자 데이터(config.json · gui_state.json · templates\\ · logs\\ · counts.json)를
        %APPDATA%\\주문자동수락 에 자동 생성·보관하고, 처음 실행 시 설치 폴더의 기본
        config.json · update_config.json · templates\\ 를 복사합니다(사용자 파일은 덮지 않음).
      - 일반 폴더(auto_accept 등)에서 파이썬으로 실행하면 예전과 100% 똑같이 그 폴더를 씁니다.
  · installer\\ 폴더: 윈도우 노트북에서 더블클릭 1번으로 주문자동수락_설치.exe 를 굽는
    제작 키트(PyInstaller spec · Inno Setup 스크립트 · build_installer.bat · 안내문).
  · 설치본(PyInstaller)에서는 [버튼 사진 추가/변경] 이 자기 자신을 --capture 로 실행해
    같은 캡처 도구를 엽니다(파이썬이 없는 PC 에서도 동작).

v2.5.1 변경점 — 자기 영역 무시(마스킹) 완전 제거 · 실전 모드 기본값 · 업데이트 안내 아이콘
  · 자기 영역 무시(exclude_rects)를 완전히 없앴습니다. v2.2~v2.5.0 은 지금 보이는 창(메인 창
    또는 미니 위젯)의 자리를 화면 캡처에서 검게 지워(마스킹) 그 자리의 버튼을 찾지 않았습니다.
    2027-01-01 실전에서 오른쪽 아래 미니 위젯 위에 배민 [신규주문] 팝업이 겹쳐 뜨자 팝업의
    [제안시간 8분 접수] 버튼까지 가려져 주문을 놓쳤습니다. 이제 메인 창·미니 위젯 모두 어떤
    경우에도 화면을 마스킹하지 않습니다. (_update_window_rect 는 항상 빈 목록을 넘기고,
    mask_rect 는 호출하지 않으며, find_match 에 exclude_rects 를 넘기지 않습니다.)
    → 어떤 사장님이 창이나 위젯을 어느 자리에 두어도(배달앱 팝업과 겹쳐도) 버튼을 찾습니다.
  · 배포판 config.json 기본값 dry_run = false — 압축을 풀거나 설치한 뒤 바로 실전 모드로
    시작합니다(예전에는 기본이 테스트 모드라 [실전 모드] 를 한 번 눌러야 했습니다).
  · [업데이트 확인] 결과가 "현재 최신 버전입니다" 처럼 정상 안내일 때 빨간 X(showerror) 대신
    파란 i(showinfo) 안내 아이콘으로 뜹니다. 공지·원격 안내도 showinfo 이고, 진짜 오류·실패
    일 때만 빨간 X(showerror)를 씁니다.

v2.5.2 변경점 — 설치본(.exe) 원클릭 자동 업데이트
  · 설치본(PyInstaller .exe)으로 실행 중일 때 [업데이트 확인] → "새 버전이 있습니다" → [예] 를 누르면
    version.json 의 installer_url(없으면 repo_url + 릴리즈 태그) 로 OrderAutoAccept_Setup.exe 를
    %TEMP%\\order_auto_accept_update\\ 에 자동으로 내려받습니다(헤더 문구: 확인 중... → 다운로드 중... →
    설치 실행 중...). 크기(1MB 이상) · MZ 서명 · installer_sha256 을 검사하고, 하나라도 어긋나면
    받은 파일을 지우고 오류 안내만 띄웁니다(앱은 그대로).
  · 내려받기가 끝나면 updater.launch_installer() 가
    OrderAutoAccept_Setup.exe /SILENT /CLOSEAPPLICATIONS /RESTARTAPPLICATIONS 로 실행하고,
    앱은 스스로 종료합니다(root.after 로 1.2초 뒤). setup.iss 는 PrivilegesRequired=admin 이라
    Windows UAC 창이 뜨고, 사용자가 [예]만 누르면 조용히 설치됩니다.
  · 설치가 끝나면 setup.iss [Run] 의 Check: WizardSilent 줄이 주문자동수락.exe 를 다시 실행합니다
    (/SILENT 에는 완료 화면이 없어 기존 postinstall+skipifsilent 줄로는 다시 켜지지 않았습니다).
    사용자 설정·버튼 사진(%APPDATA%\\주문자동수락)은 설치가 건드리지 않아 그대로 남습니다.
  · 파이썬(.py) 실행이거나 installer_url 이 없으면 예전 .zip 경로를 그대로 씁니다.
  · [업데이트 확인] 은 update_config.json 의 current_version 대신 지금 실행 중인 APP_VERSION 으로
    비교합니다 — .exe 설치가 %APPDATA% 의 옛 current_version 을 덮지 않아 같은 버전을
    "새 버전"으로 계속 안내하던 문제를 막습니다.
  · 구식 "1_설치.bat" 안내 문구(패키지 없음 · 패키지 불러오기 실패)를 설치본에 맞게 고쳤습니다.

v2.5.3 변경점 — 미니 위젯 기본 자리를 화면 왼쪽 아래로
  · 항상 위(-topmost=True) 는 그대로 유지합니다. 배민 [신규주문] 팝업은 화면 오른쪽 아래에
    뜨는 경우가 많아, 위젯이 오른쪽 아래에 있으면 항상 위 위젯이 팝업을 가릴 수 있었습니다.
  · 저장된 위젯 위치(widget_x, widget_y)가 없을 때의 기본 위치만 화면 왼쪽 아래
    (x = 16, y = 작업표시줄 바로 위)로 바꿉니다. 끌어서 옮긴 위치는 예전처럼 그대로 기억합니다.
    → 이미 v2.5.2 이하에서 오른쪽 아래에 위젯을 둔 분은 위젯을 한 번 끌어 왼쪽으로 옮기면 됩니다.

v2.5.4 변경점 — 설정 정리(편의 기능 3가지 항상 적용) · [버튼 사진 추가/변경] 옆 [?] 캡처 안내 창
  · [설정 → 편의 기능] 에서 아래 3가지를 목록에서 없앴습니다. 모두 항상 켜진 상태로 고정됩니다:
      - '시작 시 바로 위젯(최소화) 모드로' — 없앰. 예전 gui_state.json 에 true 가 남아 있어도 무시하고
        항상 일반 창으로 시작합니다.
      - '감시 중 자동 화면 잠금' — 없앰. 감시를 시작하면 항상 자동으로 잠깁니다.
      - '클릭 후 마우스 원위치' — 없앰. 버튼을 누른 뒤 마우스는 항상 원래 자리로 돌아옵니다.
    (최소화하면 미니 위젯으로 · 항상 위 고정 · 바탕화면 아이콘 · 컴퓨터 시작 시 자동 실행은 그대로)
  · [설정 열기] → 배달앱 감시 → [버튼 사진 추가/변경] 바로 옆에 [?] 도움말 버튼을 추가했습니다.
    누르면 별도 창(캡처 안내)이 열려 assets\\capture-guide.png 를 창 폭에 맞게 선명하게 보여 줍니다.
      - 창 제목줄을 끌어 옮길 수 있고, 마우스 휠로 스크롤됩니다.
      - [버튼 사진 추가/변경] 을 눌러도 안내 창은 닫히지 않아 옆에 띄워 두고 그대로 따라 할 수 있습니다.
      - 이미 열려 있으면 중복으로 만들지 않고 그 창을 앞으로 가져옵니다.
      - 다크/일반 모드 색에 맞추고, 그림을 못 찾거나 Pillow 가 없으면 3줄 안내 문구로 대신합니다.
  · (2027-01-01) 원터치 프리셋 3종 일치율 상향 — 🔥 바쁜 매장 0.80 · ⚖️ 기본 권장 0.85 ·
    🛡️ 안정형 0.90 (대기·주기·쿨타임 시간 설정은 그대로).

단축키: F9 일시정지/재개, F10 종료.
긴급 중단: 마우스를 화면 왼쪽 위 모서리로 (pyautogui FAILSAFE).
"""
from __future__ import annotations

import datetime as _dt
import importlib.util
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import types
from collections import deque
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"
STATE_PATH = BASE_DIR / "gui_state.json"
UPDATE_CONFIG_PATH = BASE_DIR / "update_config.json"
TEMPLATES_DIR = BASE_DIR / "templates"
LOG_PATH = BASE_DIR / "logs" / "auto_accept.log"
ASSETS_DIR = BASE_DIR / "assets"
ICON_ICO = ASSETS_DIR / "order_auto_accept.ico"
ICON_PNG = ASSETS_DIR / "order_auto_accept.png"

APP_NAME = "주문자동수락"
APP_VERSION = "2.5.4"
#: v2.5.0: 창 맨 아래 제작자 표기 (재배포 금지 안내)
CREATOR_LABEL = "제작: Jay27.01.01 · 무단 재배포 금지"
#: Windows 작업표시줄이 pythonw.exe 기본 아이콘 대신 이 앱의 아이콘으로 묶이게 하는 ID
APP_USER_MODEL_ID = "OrderAutoAccept.App.v2"
WINDOW_TITLE = APP_NAME
SHORTCUT_NAME = "주문자동수락.lnk"
SHORTCUT_DESCRIPTION = "주문자동수락 — 배달앱 주문 자동 접수"
SHORTCUT_FOLDERS = {"desktop": "Desktop", "startup": "Startup"}

APP_DEFS = [
    ("baemin", "배민"),
    ("coupang", "쿠팡이츠"),
    ("yogiyo", "요기요"),
    ("ddangyo", "땡겨요"),
]
APP_LABELS = dict(APP_DEFS)
#: 화면 표시 이름 → 앱 키 (엔진 이벤트에 app_key 가 없는 경우의 폴백)
APP_KEY_BY_LABEL = {label: key for key, label in APP_DEFS}

TEMPLATE_EXTS = (".png", ".jpg", ".jpeg")
#: v2.4.1: 최근 기록 ▲/▼ 이동 단계 — 1 ↔ 4 ↔ 8 ↔ 12 ↔ 16 ↔ 20 (한 단계씩)
LOG_LINE_STEPS = (1, 4, 8, 12, 16, 20)
#: 최근 기록 기본 줄 수 (단계 · gui_state.json 의 log_visible_lines 에 저장)
DEFAULT_LOG_LINES = 4
#: 호환용 이름 — 기본 줄 수
DEFAULT_LOG_VISIBLE_LINES = DEFAULT_LOG_LINES
#: 기본 창 높이에서 보이는 최근 기록 줄 수
MINI_LOG_LINES = DEFAULT_LOG_LINES
#: 최근 기록에 담아 두는 줄 수 (전체 기록은 logs\\auto_accept.log 에 계속 남음)
LOG_KEEP_LINES = 400
#: 최소 줄 수(▲로 1줄까지 줄일 수 있음)
MIN_LOG_LINES = LOG_LINE_STEPS[0]      # 1
#: 절대 최대 줄 수 — 실제 최대는 화면 남은 높이로 _max_fit_log_lines 가 계산한다 (v2.4.1)
MAX_LOG_LINES = LOG_LINE_STEPS[-1]     # 20
GEOMETRY_RE = re.compile(r"^(\d+)x(\d+)\+(-?\d+)\+(-?\d+)$")
#: Tk 의 wm geometry 문자열 — '372x520+1500+24' · '372x520-100+24' · '372x520+-100+24' 모두.
GEOMETRY_XY_RE = re.compile(r"^(\d+)x(\d+)([+-]-?\d+)([+-]-?\d+)$")

# ---- v2.3.1: 창 크기·고정 상단 · 최근 기록 줄 수 ---------------------------------
#: 설정이 펼쳐져 있을 때의 설정 스크롤 영역 어림 높이 (100% 기준)
SETTINGS_AREA_EST_PX = 360
#: 고정 상단(헤더·버튼 2줄·상태 카드·설정 열기/접기)이 필요한 높이 어림값 (100% 기준)
FIXED_TOP_EST_PX = 250
#: 최근 기록 카드에서 글줄에 쓰이지 않는 높이(카드 여백 + 머리글 한 줄 + 글상자 안쪽 여백) (100% 기준)
#: v2.3.2: 64 → 78 — 175%·1줄에서 글씨 아랫부분이 잘리지 않게 여유를 넉넉히 잡는다.
LOG_CARD_CHROME_PX = 78
#: 화면 아래쪽 작업표시줄이 차지하는 자리 (창이 그 위로만 보이게)
TASKBAR_RESERVE_PX = 48
#: v2.5.0: 창 높이는 화면 높이의 이 비율을 넘지 않는다 (92% · 작업표시줄 자리 별도)
SCREEN_HEIGHT_FRACTION = 0.92

# ---- UI 배율 (5단계 고정) ----------------------------------------------------
UI_SCALE_STEPS = (100, 125, 150, 175, 200)
DEFAULT_UI_SCALE_PCT = 100
UI_SCALE_RANGE = (100, 200, 25)            # (최소, 최대, 간격) → 정확히 5단계

# ---- 최근 기록 글꼴 크기 (v2.3) ------------------------------------------------
#: UI 배율 → 최근 기록 글꼴(pt). 100%는 작고 깔끔하게 8pt(그대로),
#: 배율이 올라가면 기존 단순 비례(8×배율 = 16pt)보다 더 시원하게 키웁니다.
LOG_FONT_SIZES = {100: 8, 125: 11, 150: 13, 175: 15, 200: 18}

# ---- 창 기본 크기 (100% 기준) ------------------------------------------------
BASE_WINDOW_W = 372
BASE_WINDOW_H = 520
MIN_WINDOW_W = 320
MIN_WINDOW_H = 360
#: 창이 화면 밖으로 나갔을 때 최소한 이만큼은 화면에 남깁니다.
MIN_VISIBLE_PX = 120

# ---- 슬라이더 범위 (v2.4: 현실적으로 축소) -----------------------------------
CONFIDENCE_RANGE = (0.60, 0.99, 0.01)      # (최소, 최대, 간격)
DELAY_RANGE = (0.5, 5.0, 0.5)              # 초기 클릭 대기(초) 0.5~5.0
SCAN_RANGE = (0.5, 5.0, 0.5)               # 감시 주기(초) 0.5~5.0
COOLDOWN_RANGE = (1.0, 10.0, 0.5)          # 쿨타임(초) 1.0~10.0

DEFAULT_COMMON = {
    "confidence": 0.85,
    "cooldown_sec": 5.0,
    "scan_interval_sec": 1.0,
    "initial_click_delay_sec": 2.5,
}

# ---- v2.4: 원터치 프리셋 3종 -------------------------------------------------
#: (config 키, 프리셋 표시 이름) — presets 의 delay/scan/cooldown 이 defaults 에 저장된다.
PRESETS = (
    {"key": "busy", "label": "🔥 바쁜 매장",
     "delay": 0.5, "scan": 1.0, "cooldown": 1.0, "confidence": 0.80},
    {"key": "basic", "label": "⚖️ 기본 권장",
     "delay": 2.5, "scan": 1.5, "cooldown": 3.0, "confidence": 0.85},
    {"key": "stable", "label": "🛡️ 안정형",
     "delay": 2.5, "scan": 1.5, "cooldown": 5.0, "confidence": 0.90},
)
PRESET_BY_KEY = {p["key"]: p for p in PRESETS}

# ---- v2.4.1: 프리셋 3버튼 활성 색상 (다크·라이트 공통 · 흰 글씨 · 파란색 미사용) ----
#: 프리셋이 눌린(활성) 상태일 때의 색 — 초록색(일시정지/감시 시작)과 확 구분되게 3색.
PRESET_ACTIVE_COLORS = {
    "busy": {"bg": "#EA580C", "hover": "#C2410C", "fg": "#FFFFFF"},    # 주황/레드오렌지
    "basic": {"bg": "#D97706", "hover": "#B45309", "fg": "#FFFFFF"},   # 골드/앰버
    "stable": {"bg": "#7C3AED", "hover": "#6D28D9", "fg": "#FFFFFF"},  # 보라/플럼
}
#: 기억해 둘 수 있는 프리셋 키
PRESET_KEYS = tuple(p["key"] for p in PRESETS)

# ---- v2.4: 미사용 자동 잠금 ---------------------------------------------------
AUTO_LOCK_IDLE_SEC = 300                 # 5분 이상 사람 입력이 없으면 자동 잠금
AUTO_LOCK_IDLE_CHECK_SEC = 1.0           # 확인 간격(초)
AUTO_CLICK_IDLE_TOLERANCE_SEC = 2.0      # OS 마지막 입력 시각이 우리 자동 클릭과 이만큼 가까우면 "사람 아님"

#: 대기 후 다시 확인했을 때 버튼 중심이 이 픽셀 수보다 멀어지면 "다른 버튼"으로 봅니다.
REMATCH_TOLERANCE_PX = 24

# ---- 바탕화면 미니 위젯 (v2.2) ------------------------------------------------
WIDGET_W = 128                              # 기본 가로 (논리 픽셀, 화면 DPI 에 따라 함께 커짐)
WIDGET_H = 74                               # 기본 세로
WIDGET_BLINK_MS = 700                       # 상태등 점멸 주기 (ms)
WIDGET_CLICK_TOLERANCE_PX = 5               # 이 이상 움직이면 클릭이 아니라 드래그
WIDGET_CLICK_MAX_SEC = 0.8                  # 이보다 오래 누르고 있으면 클릭으로 안 봄
WIDGET_MARGIN_LEFT = 16                     # 기본 위치: 화면 왼쪽 아래 여백 (v2.5.3)
WIDGET_MARGIN_BOTTOM = 64                   # 작업표시줄 바로 위
WIDGET_APP_SHORT = {"baemin": "배", "coupang": "쿠", "yogiyo": "요", "ddangyo": "땡"}
#: v2.3.2: 2줄 빠른 버튼 바의 첫 버튼 글자
WIDGET_BUTTON_TEXT = "위젯(최소화)"

# ---- v2.3.2: 러닝타임 · 헤더 업데이트 상태 ------------------------------------
#: 러닝타임 라벨을 다시 그리는 간격 (ms) — 10~30초 사이
RUNTIME_TICK_MS = 15000
#: 앱을 켜고 이만큼(ms) 뒤에 조용히 1회 업데이트를 확인한다
AUTO_UPDATE_CHECK_MS = 1500
# ---- v2.5.0: 원격 스위치 · 공지 (status.json) --------------------------------
#: 앱을 켜고 이만큼(ms) 뒤 백그라운드 스레드로 status.json 을 조용히 1회 확인한다
STATUS_CHECK_DELAY_MS = 1500
#: status.json 확인 제한 시간(초) — 넘으면 그냥 실패로 보고 아무것도 막지 않는다
STATUS_CHECK_TIMEOUT_SEC = 4.0
STATUS_BLOCK_TITLE = "공식 지원 종료 안내"
STATUS_BLOCK_MESSAGE = "공식 배포가 잠시 중단되었습니다."
STATUS_REQUIRED_UPDATE_TITLE = "새 필수 업데이트가 있습니다"
STATUS_NOTICE_TITLE = "공지 안내"
STATUS_BLOCKED_BUTTON_TEXT = "공식 배포 중단"
# ---- v2.5.0: 맨 아래 제작자 표기 푸터 ---------------------------------------
#: 푸터가 차지하는 높이 (100% 기준 px — 배율만큼 함께 커진다)
FOOTER_HEIGHT_PX = 22
UPDATE_STATUS_CHECKING = "확인 중..."
UPDATE_STATUS_LATEST = "현재 최신 버전입니다"
UPDATE_STATUS_NEEDED = "업데이트가 필요합니다"
UPDATE_STATUS_FAILED = "확인 실패"
UPDATE_STATUS_UNCONFIGURED = "업데이트 주소 미설정"
# ---- v2.5.2: 설치본(.exe) 자동 업데이트 진행 문구 -----------------------------
UPDATE_STATUS_DOWNLOADING = "다운로드 중..."
UPDATE_STATUS_INSTALLING = "설치 실행 중..."
#: 설치 파일을 실행한 뒤 앱을 스스로 종료하기까지 기다리는 시간(ms)
#: — UAC 창이 뜨는 동안 앱이 먼저 꺼져 Inno Setup 이 .exe 를 덮어쓸 수 있게 한다
INSTALLER_QUIT_DELAY_MS = 1200
#: 위젯은 테마와 상관없이 항상 차콜 다크 카드 (파란색 없음)
WIDGET_PALETTE = {
    "bg": "#1F232B",
    "border": "#3A4150",
    "text": "#F5F3EE",
    "dim": "#B0ACA4",
    "faint": "#7E7A73",
    "emerald": "#22C55E",
    "amber": "#F0A020",
    "red": "#EF4444",
    "grey": "#8A8F98",
    "transparent_key": "#010203",     # Windows -transparentcolor 로 둥근 모서리 밖을 투명하게
}
#: 상태별 (글자, 색 키) — live=실전 감시 중(초록), test=테스트 모드(앰버), paused=일시정지(빨강)
WIDGET_STATUS_TEXT = {
    "live": ("감시 중", "emerald"),
    "test": ("테스트", "amber"),
    "paused": ("일시정지", "red"),
}

#: v2.3.2: 상태 배지의 색 점과 글자 사이 간격 (100% 기준 px — 배율만큼 함께 커진다)
BADGE_DOT_GAP_PX = 7

# tkinter 는 미니 창을 실제로 열 때(run_gui)만 불러온다.
tk = None
tkfont = None
ToggleSwitch = None
StatusBadge = None
Slider = None


# --------------------------------------------------------------------------
# 0) Windows 작업표시줄 아이콘 고정 (AppUserModelID) · 아이콘 적용 도우미
# --------------------------------------------------------------------------
def set_windows_app_user_model_id(app_id: str = APP_USER_MODEL_ID, platform=None, ctypes_mod=None) -> bool:
    """Windows 작업표시줄이 pythonw.exe 기본 뱀 아이콘으로 묶이지 않게 AppUserModelID 를 지정한다.

    이 호출은 tk.Tk() 로 창을 만들기 **전에** 한 번만 하면 됩니다.
    Windows 가 아니거나 실패해도 프로그램은 그대로 동작하도록 조용히 False 를 돌려줍니다.
    """
    plat = sys.platform if platform is None else platform
    if plat != "win32":
        return False
    try:
        if ctypes_mod is None:
            import ctypes as ctypes_mod
        ctypes_mod.windll.shell32.SetCurrentProcessExplicitAppUserModelID(str(app_id))
        return True
    except Exception:
        return False


#: 모듈을 불러오는 순간(창을 만들기 전) Windows 에서 한 번 호출된다.
WINDOWS_APP_ID_SET = set_windows_app_user_model_id()


def _is_ascii_path(path) -> bool:
    try:
        str(path).encode("ascii")
        return True
    except (UnicodeEncodeError, AttributeError):
        return False


def prepare_ascii_icon_path(ico_path, candidates=None) -> Path:
    """Windows Tk 의 iconbitmap 은 한글 경로에서 실패할 수 있어 영문 경로에 한 번 복사해 둔다.

    · 이미 영문 경로면 그대로 돌려준다.
    · 한글 경로면 영문으로만 된 후보 폴더(PUBLIC · PROGRAMDATA · C:\\Temp · temp)에 복사한다.
    · 어디에도 복사할 수 없으면 원래 경로를 돌려준다 (iconphoto 가 계속 적용된다).
    """
    ico_path = Path(ico_path)
    if _is_ascii_path(ico_path):
        return ico_path
    if candidates is None:
        env = os.environ
        raw_list = [env.get("PUBLIC"), env.get("PROGRAMDATA")]
        drive = env.get("SystemDrive")
        if drive:
            raw_list.append(drive.rstrip("\\/") + os.sep + "Temp")
        raw_list.append(tempfile.gettempdir())
        candidates = [Path(raw) / "order_auto_accept_v2" for raw in raw_list if raw]
    try:
        data = ico_path.read_bytes()
    except OSError:
        return ico_path
    for folder in candidates:
        try:
            folder = Path(folder)
            if not _is_ascii_path(folder):
                continue
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / ico_path.name
            if not _is_ascii_path(target):
                target = folder / "order_auto_accept.ico"
            if (not target.is_file()) or target.read_bytes() != data:
                target.write_bytes(data)
            return target
        except Exception:
            continue
    return ico_path


def apply_icon_to_window(win, ico_path, png_path, is_windows=None, photo_cls=None):
    """창 하나(tk.Tk 또는 위젯 Toplevel)에 아이콘을 적용하고 PhotoImage 참조를 돌려준다.

    · Windows: iconbitmap(default=영문경로 ico) → 실패하면 iconbitmap(경로) 로 한 번 더 시도
    · 모든 OS: iconphoto(True, PhotoImage(png)) — 돌려준 참조를 인스턴스에 꼭 보관해야
      가비지 컬렉션으로 아이콘이 사라지지 않습니다.
    """
    if is_windows is None:
        is_windows = (os.name == "nt")
    ico_path = Path(ico_path)
    png_path = Path(png_path)
    if is_windows and ico_path.is_file():
        bmp_path = prepare_ascii_icon_path(ico_path)
        try:
            win.iconbitmap(default=str(bmp_path))
        except Exception:
            try:
                win.iconbitmap(str(bmp_path))
            except Exception:
                pass
    photo = None
    try:
        cls = photo_cls or getattr(tk, "PhotoImage", None)
        if cls is not None and png_path.is_file():
            img = cls(file=str(png_path))
            width = int(img.width()) if hasattr(img, "width") else 256
            factor = max(1, int(round(width / 32.0)))
            if factor > 1 and hasattr(img, "subsample"):
                img = img.subsample(factor, factor)
            photo = img
            try:
                win.iconphoto(True, img)
            except Exception:
                pass
    except Exception:
        photo = None
    return photo



# --------------------------------------------------------------------------
# 0-5) v2.5.0 — 사용자 데이터 위치 (Program Files 설치본 → %APPDATA%)
# --------------------------------------------------------------------------
APP_DATA_DIR_NAME = "주문자동수락"
#: %APPDATA%\주문자동수락 에 두는 사용자 데이터
DATA_FILE_NAMES = ("config.json", "gui_state.json", "counts.json")
DATA_DIR_NAMES = ("templates", "logs")


def is_protected_install_dir(app_dir) -> bool:
    """설치 폴더가 Program Files / Windows 처럼 쓰기 불가인 표준 위치인지 ( 이름 기준 )."""
    try:
        text = os.path.normpath(str(app_dir)).replace("/", "\\").lower().rstrip("\\")
    except Exception:
        return False
    if "\\windows\\" in (text + "\\") or text.endswith("\\windows"):
        return True
    for root in ("\\program files", "\\program files (x86)"):
        idx = text.find(root)
        if idx != -1:
            rest = text[idx + len(root):]
            if rest == "" or rest.startswith("\\"):
                return True
    return False


def is_writable_dir(path) -> bool:
    """폴더에 실제로 파일을 만들 수 있는지 (없으면 만들어 보고 확인)."""
    try:
        path = Path(path)
        path.mkdir(parents=True, exist_ok=True)
        probe = path / f".oaa_write_test_{os.getpid()}_{int(time.time() * 1000)}"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        try:
            probe.unlink()
        except OSError:
            pass
        return True
    except Exception:
        return False


class AppPaths:
    """v2.5.0 — 프로그램 파일 위치(resource_dir)와 사용자 데이터 위치(data_dir) 묶음.

    · app_dir      : .exe(또는 gui.pyw)가 있는 설치 폴더
    · resource_dir : main.py·updater.py·assets·기본 templates 가 있는 곳
                     (PyInstaller 로 묶으면 sys._MEIPASS, 아니면 app_dir)
    · data_dir     : config.json · gui_state.json · templates\\ · logs\\ · counts.json 을 두는 곳.
                     Program Files 설치본/PyInstaller 실행본은 %APPDATA%\\주문자동수락,
                     일반 폴더에서 파이썬으로 실행하면 예전처럼 그 폴더 그대로.
    """

    def __init__(self, app_dir, resource_dir, data_dir, frozen: bool = False,
                 uses_appdata: bool = False):
        self.app_dir = Path(app_dir)
        self.resource_dir = Path(resource_dir)
        self.data_dir = Path(data_dir)
        self.frozen = bool(frozen)
        self.uses_appdata = bool(uses_appdata)

    def resource(self, *parts) -> Path:
        return self.resource_dir.joinpath(*parts)

    def data(self, *parts) -> Path:
        return self.data_dir.joinpath(*parts)

    def find_resource(self, *parts) -> Path:
        """resource_dir 우선, 없으면 data_dir 에서 찾는다 (아이콘 등)."""
        found = self.resource_dir.joinpath(*parts)
        if found.exists():
            return found
        return self.data_dir.joinpath(*parts)


def resolve_paths(app_dir=None, frozen=None, env=None, writable_fn=None, home=None) -> AppPaths:
    """v2.5.0 — 지금 실행 환경에 맞는 AppPaths 를 고른다.

    · PyInstaller(frozen) 실행이거나 설치 폴더가 Program Files·쓰기 불가 폴더면
      → 사용자 데이터는 %APPDATA%\\주문자동수락.
    · 일반 폴더(auto_accept 등)에서 파이썬으로 실행하면
      → 예전과 100% 똑같이 그 폴더를 그대로 쓴다.
    """
    is_frozen = bool(getattr(sys, "frozen", False)) if frozen is None else bool(frozen)
    if app_dir is None:
        if is_frozen:
            app_dir = Path(sys.executable).resolve().parent
        else:
            app_dir = BASE_DIR
    app_dir = Path(app_dir)
    meipass = getattr(sys, "_MEIPASS", None) if is_frozen else None
    resource_dir = Path(meipass) if meipass else app_dir
    checker = writable_fn if writable_fn is not None else is_writable_dir
    try:
        writable = bool(checker(app_dir))
    except Exception:
        writable = False
    protected = is_protected_install_dir(app_dir) or is_protected_install_dir(resource_dir)
    uses_appdata = bool(is_frozen or protected or not writable)
    if uses_appdata:
        env_map = os.environ if env is None else env
        appdata = str(env_map.get("APPDATA") or "").strip()
        if not appdata:
            base_home = Path(home) if home is not None else Path.home()
            appdata = str(base_home / "AppData" / "Roaming")
        data_dir = Path(appdata) / APP_DATA_DIR_NAME
    else:
        data_dir = app_dir
    return AppPaths(app_dir, resource_dir, data_dir, frozen=is_frozen,
                    uses_appdata=uses_appdata)


def prepare_data_dir(paths: AppPaths) -> dict:
    """v2.5.0 — %APPDATA% 모드 첫 실행 준비.

    데이터 폴더·하위 폴더(templates\\*, logs)를 만들고, 설치 폴더에 있는 기본
    config.json · update_config.json · templates\\ 를 아직 없을 때만 복사한다.
    (사용자가 고친 config.json 과 찍은 버튼 사진은 절대 덮지 않는다)
    """
    report = {"created_dir": False, "copied": []}
    if not getattr(paths, "uses_appdata", False):
        return report
    data_dir = Path(paths.data_dir)
    if not data_dir.exists():
        try:
            data_dir.mkdir(parents=True, exist_ok=True)
            report["created_dir"] = True
        except OSError:
            pass
    for sub in ("logs", "templates", "templates/baemin", "templates/coupang",
                "templates/yogiyo", "templates/ddangyo"):
        try:
            (data_dir / sub).mkdir(parents=True, exist_ok=True)
        except OSError:
            pass
    for name in ("config.json", "update_config.json"):
        dst = data_dir / name
        if dst.exists():
            continue
        src = Path(paths.resource_dir) / name
        if not src.is_file():
            src = Path(paths.app_dir) / name
        if src.is_file():
            try:
                shutil.copy2(src, dst)
                report["copied"].append(name)
            except OSError:
                pass
    src_tpl = Path(paths.resource_dir) / "templates"
    if not src_tpl.is_dir():
        src_tpl = Path(paths.app_dir) / "templates"
    if src_tpl.is_dir():
        dst_tpl = data_dir / "templates"
        try:
            for p in sorted(src_tpl.rglob("*")):
                if not p.is_file():
                    continue
                rel = p.relative_to(src_tpl)
                target = dst_tpl / rel
                if target.exists():
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, target)
                report["copied"].append("templates/" + rel.as_posix())
        except OSError:
            pass
    return report


# --------------------------------------------------------------------------
# 1) main.py(기존 감시 프로그램) 불러오기
# --------------------------------------------------------------------------
def load_core(base_dir: Path = BASE_DIR):
    """같은 폴더의 main.py 를 모듈로 불러와 설정 해석·이미지 매칭 함수를 그대로 재사용한다."""
    path = Path(base_dir) / "main.py"
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("delivery_auto_accept_core", str(path))
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    # pythonw(콘솔 없음)에서는 sys.stdout 이 None 이라 main.py 의 print(say) 가 오류를 낸다.
    # 콘솔 대신 미니 창 로그를 쓰므로 main.py 쪽 say 출력은 조용히 비운다.
    module.say = lambda *_args, **_kwargs: None
    return module


def load_updater(base_dir: Path = BASE_DIR):
    """같은 폴더의 updater.py 를 모듈로 불러온다 (없으면 None — 업데이트 버튼은 안내만)."""
    path = Path(base_dir) / "updater.py"
    if not path.is_file():
        return None
    try:
        spec = importlib.util.spec_from_file_location("order_auto_accept_updater", str(path))
        if spec is None or spec.loader is None:
            return None
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        return module
    except Exception:
        return None


def _as_bool(value, default: bool = True) -> bool:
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


# --------------------------------------------------------------------------
# 1-1) UI 배율 · 창 위치 보정 · 높이 계산 (순수 함수 — 테스트하기 쉽게 분리)
# --------------------------------------------------------------------------
def snap_ui_scale_pct(value) -> int:
    """UI 배율을 100/125/150/175/200 다섯 단계 중 가장 가까운 값으로 맞춘다."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        return DEFAULT_UI_SCALE_PCT
    if number != number:  # NaN
        return DEFAULT_UI_SCALE_PCT
    return int(min(UI_SCALE_STEPS, key=lambda step: (abs(step - number), step)))


def ui_scale_factor(pct) -> float:
    """배율 퍼센트 → 곱하는 값 (100 → 1.0, 150 → 1.5)."""
    return snap_ui_scale_pct(pct) / 100.0


def log_font_size_for(pct) -> int:
    """최근 기록 글꼴 포인트 크기 (v2.3) — 100→8, 125→11, 150→13, 175→15, 200→18."""
    return int(LOG_FONT_SIZES[snap_ui_scale_pct(pct)])


def log_line_height_for(font_size) -> int:
    """최근 기록 한 줄 높이(픽셀) 어림값 — v2.3.2 부터 글꼴 크기의 2.15배(100% 8pt → 17px).

    `_apply_panel_heights` 가 창 높이로 보이는 줄 수를 셀 때 씁니다.
    실제 Tk 글줄 높이(줄간격 포함)보다 조금 넉넉하게 잡아, 175%·1줄처럼 여유가 없을 때도
    글씨 아랫부분이 잘리지 않게 합니다.
    """
    try:
        size = float(font_size)
    except (TypeError, ValueError):
        size = 8.0
    return max(17, int(round(size * 2.15)))


def scaled(value, factor: float) -> int:
    """픽셀·글꼴 크기를 배율에 맞춰 키운다 (최소 1)."""
    try:
        base = float(value)
    except (TypeError, ValueError):
        return int(value) if isinstance(value, int) else 1
    return max(1, int(round(base * float(factor))))


def format_runtime(seconds) -> str:
    """감시 경과 시간(초) → '(0H 05M)' · '(1H 36M)' 형식 (v2.3.2)."""
    try:
        total = max(0, int(float(seconds)))
    except (TypeError, ValueError):
        total = 0
    hours, rem = divmod(total, 3600)
    minutes = rem // 60
    return f"({hours}H {minutes:02d}M)"


def snap_log_visible_lines(value, pct=DEFAULT_UI_SCALE_PCT) -> int:
    """최근 기록 줄 수를 단계 LOG_LINE_STEPS (1·4·8·12·16·20) 중 가장 가까운 단계로 맞춘다.

    v2.4.1: 배율별 인위적 최대치를 없앴다. 1줄 ~ 20줄(MAX_LOG_LINES) 안에서 가장 가까운
    단계를 고르고(같은 거리면 작은 쪽), 읽을 수 없으면 기본 4줄(DEFAULT_LOG_LINES).
    pct 인자는 예전 호출 호환용으로 남겨 둔다 (배율과 무관하게 같은 단계를 쓴다).
    """
    try:
        number = float(value)
    except (TypeError, ValueError):
        return int(DEFAULT_LOG_LINES)
    if number != number:  # NaN
        return int(DEFAULT_LOG_LINES)
    number = int(round(max(MIN_LOG_LINES, min(MAX_LOG_LINES, number))))
    if number in LOG_LINE_STEPS:
        return int(number)
    return int(min(LOG_LINE_STEPS, key=lambda s: (abs(s - number), s)))


def clamp_log_lines(value, pct=DEFAULT_UI_SCALE_PCT) -> int:
    """호환용 — 최근 기록 줄 수를 LOG_LINE_STEPS 안으로 맞춘다 (v2.4.1)."""
    return snap_log_visible_lines(value, pct)


def log_line_step_limit(max_fit) -> int:
    """화면에 들어가는 최대 줄 수(max_fit) 안에서 닿는 마지막 단계 (v2.4.1).

    예: max_fit=8 → 8, max_fit=17 → 16, max_fit=3 → 1. 최소 1줄.
    """
    try:
        fit = int(max_fit)
    except (TypeError, ValueError):
        fit = MAX_LOG_LINES
    allowed = [s for s in LOG_LINE_STEPS if s <= fit]
    return int(allowed[-1]) if allowed else int(MIN_LOG_LINES)


def next_log_step(current, max_fit=None) -> int:
    """▼ — 이전 단계에서 다음 단계로 (max_fit 안에 닿는 단계까지만). 없으면 그대로."""
    cur = snap_log_visible_lines(current)
    limit = MAX_LOG_LINES if max_fit is None else log_line_step_limit(max_fit)
    higher = [s for s in LOG_LINE_STEPS if cur < s <= limit]
    return int(higher[0]) if higher else cur


def prev_log_step(current) -> int:
    """▲ — 이전 단계로. 더 낮은 단계가 없으면 1줄 그대로."""
    cur = snap_log_visible_lines(current)
    lower = [s for s in LOG_LINE_STEPS if s < cur]
    return int(lower[-1]) if lower else cur


def last_input_idle_sec(platform=None, reader=None):
    """Windows GetLastInputInfo 로 마지막 사람 입력 후 경과 초를 돌려준다 (v2.4).

    · 비Windows·실패·정보 없음 → None (조용히 포기)
    · reader: 테스트용 — 밀리초 값을 돌려주는 함수
    """
    if reader is not None:
        try:
            ms = reader()
            if ms is None:
                return None
            return max(0.0, float(ms) / 1000.0)
        except Exception:
            return None
    plat = sys.platform if platform is None else platform
    if plat != "win32":
        return None
    try:
        import ctypes

        class _LASTINPUTINFO(ctypes.Structure):
            _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]

        info = _LASTINPUTINFO()
        info.cbSize = ctypes.sizeof(_LASTINPUTINFO)
        user32 = ctypes.windll.user32
        if not user32.GetLastInputInfo(ctypes.byref(info)):
            return None
        tick = int(user32.GetTickCount())
        elapsed_ms = (tick - int(info.dwTime)) & 0xFFFFFFFF
        return max(0.0, elapsed_ms / 1000.0)
    except Exception:
        return None


def anchored_window_x(x, cur_w, new_w, screen_w) -> int:
    """창 크기가 cur_w → new_w 로 바뀔 때의 새 왼쪽 좌표 (v2.3.2 스마트 앵커).

    · 창의 가로 중심이 화면 오른쪽 절반(x + cur_w/2 > screen_w/2)이면 **오른쪽 가장자리**를
      고정한다 → 오른쪽에 둔 창은 배율을 키우거나 설정을 펼쳐도 오른쪽 끝이 제자리에 있고
      왼쪽으로만 늘어난다. 줄일 때도 오른쪽 끝이 고정된 채 왼쪽으로 쏙 줄어든다.
    · 왼쪽 절반이면 기존처럼 왼쪽 가장자리를 고정한다 (new_x = x).
    """
    try:
        x = int(x)
        cur_w = int(cur_w)
        new_w = int(new_w)
        screen_w = int(screen_w)
    except (TypeError, ValueError):
        return int(x) if isinstance(x, (int, float)) else 0
    if screen_w > 0 and cur_w > 0 and (x + cur_w / 2.0) > (screen_w / 2.0):
        return x + cur_w - new_w
    return x


def _parse_geom_offset(token) -> int:
    """'+1500' · '-100' · '+-100' → 부호 있는 정수."""
    text = str(token).replace("+-", "-").replace("-+", "-").strip()
    sign = -1 if text.startswith("-") else 1
    digits = text.lstrip("+-")
    return sign * int(digits or 0)


def parse_window_geometry(text):
    """창 geometry 문자열 → (w, h, x, y). 못 읽으면 None.

    Tk 는 음수 좌표를 '372x520-100+24' 처럼 적고, 이 앱이 gui_state.json 에 적는 문자열은
    '372x520+-100+24' 형태라 둘 다 읽습니다.
    """
    match = GEOMETRY_XY_RE.match(str(text or "").strip())
    if not match:
        return None
    try:
        w = int(match.group(1))
        h = int(match.group(2))
        x = _parse_geom_offset(match.group(3))
        y = _parse_geom_offset(match.group(4))
    except (TypeError, ValueError):
        return None
    if w <= 0 or h <= 0:
        return None
    return w, h, x, y


def target_window_size(pct, scale: float = 1.0, settings_open: bool = False,
                       log_lines=DEFAULT_LOG_LINES) -> tuple:
    """UI 배율·설정 열림·최근 기록 줄 수에 맞는 창 목표 크기 (w, h).

    v2.3.0 까지는 'max(현재 크기, base)' 로만 잡아서 배율을 200% → 100% 로 되돌리면
    창이 줄지 않고 글씨만 작아졌습니다. v2.3.1 부터는 언제나 이 목표 크기로 맞춥니다.
    (v2.3.1 추가: 최근 기록 줄 수도 창 높이를 정하는 기준 — 기본 4줄)
    """
    factor = ui_scale_factor(pct)
    try:
        scale = max(0.5, float(scale))
    except (TypeError, ValueError):
        scale = 1.0
    lines = snap_log_visible_lines(log_lines, pct)
    w = max(MIN_WINDOW_W // 2, int(round(BASE_WINDOW_W * scale * factor)))
    fixed_h = scaled(FIXED_TOP_EST_PX, factor)
    line_h = log_line_height_for(log_font_size_for(pct))
    log_h = scaled(LOG_CARD_CHROME_PX, factor) + lines * line_h
    extra = scaled(SETTINGS_AREA_EST_PX, factor) if settings_open else 0
    h = max(MIN_WINDOW_H // 2, int(fixed_h + log_h + extra))
    return w, h


def fit_window_in_screen(x, y, w, h, screen_w: int, screen_h: int,
                         taskbar: int = TASKBAR_RESERVE_PX) -> tuple:
    """새 크기 (w, h) 가 화면 오른쪽·아래(작업표시줄 위)를 넘칠 때만 창을 최소한으로 당긴다.

    v2.3.1: 모니터 오른쪽 끝/아래 끝에 창을 두고 배율을 올리거나 설정을 펼치면
    창의 오른쪽·아래가 화면 밖으로 잘리지 않게 한다. 화면 안에 다 들어오면
    (x, y) 는 손대지 않는다 — 평소 위치는 그대로 고정.
    """
    try:
        x, y, w, h = int(x), int(y), int(w), int(h)
        screen_w, screen_h = int(screen_w), int(screen_h)
    except (TypeError, ValueError):
        return x, y
    if screen_w > 0 and x + w > screen_w:
        x = max(0, screen_w - w)
    bottom_limit = screen_h - max(0, int(taskbar))
    if screen_h > 0 and y + h > bottom_limit:
        y = max(0, bottom_limit - h)
    return x, y


def clamp_window_rect(x, y, w, h, screen_w: int, screen_h: int,
                      min_visible: int = MIN_VISIBLE_PX) -> tuple:
    """창 위치·크기를 화면 안으로 보정한다 (듀얼 모니터를 빼거나 해상도를 바꿔
    저장된 좌표가 화면 밖이 되어도 창이 사라져 보이지 않게).

    반환: (x, y, w, h) — 정수
    · 크기는 화면보다 크지 않게 줄인다.
    · 오른쪽·아래로 완전히 벗어나면 최소 min_visible 픽셀은 화면에 걸치게 당긴다.
    · 위로는 올라가지 않게(y >= 0) 해서 타이틀바를 잡을 수 있게 한다.
    """
    try:
        screen_w = max(200, int(screen_w))
        screen_h = max(200, int(screen_h))
    except (TypeError, ValueError):
        screen_w, screen_h = 1920, 1080
    try:
        w = int(round(float(w)))
        h = int(round(float(h)))
        x = int(round(float(x)))
        y = int(round(float(y)))
    except (TypeError, ValueError):
        w, h, x, y = BASE_WINDOW_W, BASE_WINDOW_H, screen_w - BASE_WINDOW_W - 24, 24
    min_visible = max(40, min(int(min_visible), screen_w, screen_h))
    w = max(min_visible, min(w, screen_w))
    h = max(MIN_VISIBLE_PX, min(h, screen_h))
    # x: [-(w - min_visible), screen_w - min_visible] 범위로 당긴다
    x_max = screen_w - min_visible
    x_min = -(w - min_visible)
    x = min(max(x, x_min), x_max)
    y_max = screen_h - min_visible
    y = min(max(y, 0), y_max)
    return x, y, w, h


def compute_panel_heights(window_h, cards_need_h, min_cards_h: int = 150,
                          min_log_h: int = 90) -> tuple:
    """창 높이와 카드가 필요한 높이로부터 (카드 영역 높이, 최근 기록 영역 높이)를 계산한다.

    · 창이 넉넉하면: 카드는 필요한 만큼만 쓰고, 남는 높이는 전부 최근 기록이 가져간다.
    · 창이 작으면: 최근 기록을 min_log_h 까지 줄이고, 그래도 모자라면 카드 영역이
      줄면서(안에서 스크롤) 최근 기록은 min_log_h 를 지킨다.
    """
    try:
        window_h = int(window_h)
        cards_need_h = int(cards_need_h)
    except (TypeError, ValueError):
        return int(min_cards_h), int(min_log_h)
    window_h = max(120, window_h)
    cards_need_h = max(40, cards_need_h)
    min_log_h = max(40, int(min_log_h))
    min_cards_h = max(40, int(min_cards_h))
    if window_h - cards_need_h >= min_log_h:
        return cards_need_h, window_h - cards_need_h
    log_h = min_log_h
    cards_h = window_h - log_h
    if cards_h < min_cards_h:
        cards_h = max(60, min(min_cards_h, window_h - 40))
        log_h = max(40, window_h - cards_h)
    return cards_h, log_h


def log_lines_for_height(px, line_h: int = 16, min_lines: int = MIN_LOG_LINES) -> int:
    """최근 기록 영역의 픽셀 높이에서 보여 줄 수 있는 줄 수."""
    try:
        px = float(px)
        line_h = max(8.0, float(line_h))
    except (TypeError, ValueError):
        return int(min_lines)
    lines = int((px - 10) // line_h)
    return max(int(min_lines), lines)


# --------------------------------------------------------------------------
# 2) config.json (기존 키 보존하며 안전하게 저장)
# --------------------------------------------------------------------------
class ConfigSaveError(Exception):
    """config.json 을 읽거나 저장하지 못했을 때."""


def _read_config(path: Path):
    path = Path(path)
    if not path.exists():
        return {}, None
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ConfigSaveError(f"config.json 인코딩을 읽지 못했습니다: {exc}")
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ConfigSaveError(
            f"config.json 형식이 올바르지 않습니다 (줄 {exc.lineno}, {exc.msg})."
        )
    if not isinstance(data, dict):
        raise ConfigSaveError("config.json의 최상위 내용은 { ... } 형태여야 합니다.")
    return data, raw


def _merge_patch(target: dict, patch: dict) -> dict:
    for key, value in patch.items():
        if isinstance(value, dict) and isinstance(target.get(key), dict):
            _merge_patch(target[key], value)
        else:
            target[key] = value
    return target


def _new_default_config() -> dict:
    return {
        "_설명": (
            "주문자동수락 v2 설정. dry_run이 true(기본값)이면 실제 클릭 없이 감지 기록만 남깁니다."
        ),
        "dry_run": True,
        "restore_mouse": True,
        "defaults": dict(DEFAULT_COMMON),
        "apps": {key: {"enabled": True, "label": label} for key, label in APP_DEFS},
    }


def patch_config(patch: dict, path: Path = CONFIG_PATH, backup: bool = True) -> dict:
    """config.json 에서 patch 에 적은 키만 바꿔 저장한다.

    - 기존 파일의 다른 키·값(_설명, defaults, 앱별 confidence 등)은 그대로 보존한다.
    - 저장 전 원본을 config.json.bak 으로 백업하고, 임시 파일에 쓴 뒤 한 번에 교체한다.
    """
    path = Path(path)
    data, raw = _read_config(path)
    if raw is None:
        data = _new_default_config()
    _merge_patch(data, patch)
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    tmp = path.with_name(path.name + ".tmp")
    try:
        if backup and raw is not None:
            path.with_name(path.name + ".bak").write_bytes(raw)
        tmp.write_text(text, encoding="utf-8")
        os.replace(tmp, path)
    except OSError as exc:
        try:
            tmp.unlink(missing_ok=True)
        except OSError:
            pass
        raise ConfigSaveError(f"config.json을 저장하지 못했습니다: {exc}")
    return data


def get_dry_run(cfg: dict) -> bool:
    return _as_bool(cfg.get("dry_run", True), True)


def get_restore_mouse(cfg: dict) -> bool:
    """클릭 후 마우스 원위치 복귀 — v2.5.4: 설정에서 없앴고 항상 True 로 고정한다.

    예전 config.json 에 restore_mouse=false 가 남아 있어도 무시하고 항상 원래 자리로 돌아옵니다.
    (호출부·예전 테스트 호환을 위해 함수 이름은 그대로 둡니다)
    """
    return True


def get_app_enabled(cfg: dict, key: str) -> bool:
    apps = cfg.get("apps")
    raw = apps.get(key) if isinstance(apps, dict) else None
    if isinstance(raw, dict) and "enabled" in raw:
        return _as_bool(raw.get("enabled"), True)
    return True


def get_common_settings(cfg: dict) -> dict:
    """config.json 의 defaults 값을 범위 안으로 정리해 읽는다 (구버전 config 호환).

    v2.4: 슬라이더 범위를 현실적으로 줄이며 범위 밖 값은 로드할 때 자동으로 클램프한다
    (초기 클릭 대기 0.5~5.0초 · 감시 주기 0.5~5.0초 · 쿨타임 1.0~10.0초).
    """
    defaults_cfg = cfg.get("defaults") if isinstance(cfg, dict) else None
    if not isinstance(defaults_cfg, dict):
        defaults_cfg = {}
    return {
        "confidence": round(clamp_float(
            defaults_cfg.get("confidence", DEFAULT_COMMON["confidence"]),
            DEFAULT_COMMON["confidence"], 0.30, 0.99,
        ), 2),
        "cooldown_sec": round(clamp_float(
            defaults_cfg.get("cooldown_sec", DEFAULT_COMMON["cooldown_sec"]),
            DEFAULT_COMMON["cooldown_sec"], COOLDOWN_RANGE[0], COOLDOWN_RANGE[1],
        ), 2),
        "scan_interval_sec": round(clamp_float(
            defaults_cfg.get("scan_interval_sec", DEFAULT_COMMON["scan_interval_sec"]),
            DEFAULT_COMMON["scan_interval_sec"], SCAN_RANGE[0], SCAN_RANGE[1],
        ), 2),
        "initial_click_delay_sec": round(clamp_float(
            defaults_cfg.get("initial_click_delay_sec", DEFAULT_COMMON["initial_click_delay_sec"]),
            DEFAULT_COMMON["initial_click_delay_sec"], DELAY_RANGE[0], DELAY_RANGE[1],
        ), 2),
    }


def get_app_confidences(cfg: dict) -> dict:
    """앱별 일치율: apps.<앱>.confidence 가 있으면 그것(예: 배민 0.75 보존), 없으면 defaults.confidence."""
    common = get_common_settings(cfg)
    apps_cfg = cfg.get("apps") if isinstance(cfg, dict) else None
    if not isinstance(apps_cfg, dict):
        apps_cfg = {}
    result = {}
    for key, _label in APP_DEFS:
        raw = apps_cfg.get(key)
        value = raw.get("confidence") if isinstance(raw, dict) else None
        result[key] = round(clamp_float(value, common["confidence"], 0.30, 0.99), 2)
    return result


# --------------------------------------------------------------------------
# 3) templates 폴더 이미지 세기 · 불러오기
# --------------------------------------------------------------------------
def list_template_images(folder: Path) -> list:
    """templates/<앱> 폴더의 버튼 사진(.png/.jpg/.jpeg) 목록."""
    folder = Path(folder)
    if not folder.is_dir():
        return []
    return sorted(
        p for p in folder.iterdir()
        if p.is_file() and p.suffix.lower() in TEMPLATE_EXTS and not p.name.startswith(".")
    )


def count_app_templates(templates_dir: Path, app_key: str) -> int:
    return len(list_template_images(Path(templates_dir) / app_key))


def template_counts(templates_dir: Path = TEMPLATES_DIR) -> dict:
    return {key: count_app_templates(templates_dir, key) for key, _ in APP_DEFS}


def load_app_templates(core, templates_dir: Path, app_key: str) -> list:
    """main.py 의 load_templates 와 같은 방식으로 흑백 템플릿을 준비 (.jpg/.jpeg 포함, 한글 경로 지원)."""
    cv2 = getattr(core, "cv2", None)
    templates = []
    if cv2 is None:
        return templates
    template_type = getattr(core, "TemplateImage", None)
    unicode_loader = getattr(core, "load_gray_unicode", None)
    for path in list_template_images(Path(templates_dir) / app_key):
        gray = None
        if callable(unicode_loader):
            try:
                gray = unicode_loader(path)
            except Exception:
                gray = None
        if gray is None:
            try:
                image = cv2.imread(str(path), cv2.IMREAD_COLOR)
                if image is None:
                    continue
                gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            except Exception:
                continue
        if template_type is not None:
            templates.append(template_type(path=path, name=path.name, gray=gray))
        else:
            templates.append(types.SimpleNamespace(path=path, name=path.name, gray=gray))
    return templates


# --------------------------------------------------------------------------
# 4) 미니 창 자체 상태 (gui_state.json) · 오늘 접수 건수
# --------------------------------------------------------------------------
def read_state(path: Path = STATE_PATH) -> dict:
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def update_state(changes: dict, path: Path = STATE_PATH) -> dict:
    """gui_state.json 에 항목을 합쳐 저장한다 (테마·창 위치·오늘 건수 보관)."""
    path = Path(path)
    data = read_state(path)
    data.update(changes)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, path)
    except OSError:
        pass
    return data


def window_rect_from_state(state: dict) -> dict:
    """gui_state.json 에서 창 위치·크기를 읽는다.

    v2.1 은 window_x / window_y / window_w / window_h 에 따로저장합니다.
    v2 가 남겨 둔 geometry("372x520+1200+24") 문자열도 그대로 읽어 복원합니다.
    반환: {"x", "y", "w", "h"} 또는 {} (저장된 값 없음)
    """
    state = state if isinstance(state, dict) else {}
    rect = {}
    for key, name in (("window_x", "x"), ("window_y", "y"),
                      ("window_w", "w"), ("window_h", "h")):
        value = state.get(key)
        if isinstance(value, bool):
            continue
        if isinstance(value, (int, float)):
            rect[name] = int(round(value))
        elif isinstance(value, str):
            try:
                rect[name] = int(round(float(value.strip())))
            except ValueError:
                pass
    if all(k in rect for k in ("x", "y", "w", "h")):
        return rect
    match = GEOMETRY_RE.match(str(state.get("geometry") or ""))
    if match:
        w, h, x, y = (int(g) for g in match.groups())
        return {"x": x, "y": y, "w": w, "h": h}
    return {}


def widget_pos_from_state(state: dict) -> dict:
    """gui_state.json 에서 위젯 마지막 위치(widget_x, widget_y)를 읽는다. 없으면 {}."""
    state = state if isinstance(state, dict) else {}
    pos = {}
    for key, name in (("widget_x", "x"), ("widget_y", "y")):
        value = state.get(key)
        if isinstance(value, bool):
            continue
        if isinstance(value, (int, float)):
            pos[name] = int(round(value))
        elif isinstance(value, str):
            try:
                pos[name] = int(round(float(value.strip())))
            except ValueError:
                pass
    return pos if all(k in pos for k in ("x", "y")) else {}


def clamp_widget_pos(x, y, w, h, screen_w, screen_h):
    """위젯이 화면 밖으로 나가지 않게 좌표를 보정한다 (위젯 전체가 화면 안에 남게)."""
    try:
        x = int(round(float(x)))
        y = int(round(float(y)))
    except (TypeError, ValueError):
        x, y = 0, 0
    max_x = max(0, int(screen_w) - int(w))
    max_y = max(0, int(screen_h) - int(h))
    return max(0, min(max_x, x)), max(0, min(max_y, y))


def default_widget_pos(w, h, screen_w, screen_h):
    """v2.5.3 — 저장된 위치가 없을 때 미니 위젯의 기본 자리: 화면 왼쪽 아래(작업표시줄 바로 위).

    항상 위(-topmost) 위젯이 화면 오른쪽 아래에 뜨는 배민 [신규주문] 팝업을 가리지 않도록
    왼쪽 아래에 둔다. 화면 밖으로 나가지 않게 clamp_widget_pos 로 보정한 좌표를 돌려준다.
    """
    x = WIDGET_MARGIN_LEFT
    y = int(screen_h) - int(h) - WIDGET_MARGIN_BOTTOM
    return clamp_widget_pos(x, y, w, h, screen_w, screen_h)


def get_gui_prefs(path: Path = STATE_PATH) -> dict:
    """창 설정. 테마는 저장값이 없으면(처음 실행) 항상 다크 톤."""
    state = read_state(path)
    theme = state.get("theme")
    if theme not in ("dark", "light"):
        theme = "dark"
    ui_scale_pct = snap_ui_scale_pct(state.get("ui_scale_pct", DEFAULT_UI_SCALE_PCT))
    # v2.4.1: 최근 기록 줄 수는 LOG_LINE_STEPS (1·4·8·12·16·20) 단계로 맞춘다
    raw_lines = state.get("log_visible_lines", DEFAULT_LOG_LINES)
    # v2.4.1: 마지막으로 누른 프리셋 기억 (busy/basic/stable 중 하나, 없거나 수동 변경 시 None)
    last_preset = state.get("last_preset")
    if last_preset not in PRESET_BY_KEY:
        last_preset = None
    # last_preset 키가 있는데 값이 None → 슬라이더를 직접 움직여 해둔 커스텀 상태
    preset_manual = ("last_preset" in state) and (state.get("last_preset") is None)
    return {
        "theme": theme,
        # v2.3.2: 메인 창의 '항상 위 고정' 기본값 OFF — 오른쪽 위·아래에 뜨는 배달앱 주문 팝업을
        # 가리지 않도록. 저장된 값이 있으면 그 값을 따른다(기존 사용자는 [설정 → 편의 기능]에서 끄기).
        # v2.4: 항상 위일 때만 메인 창 영역을 감시 제외(exclude_rects)로 마스킹한다.
        "always_on_top": _as_bool(state.get("always_on_top", False), False),
        "geometry": str(state.get("geometry") or ""),
        "window": window_rect_from_state(state),
        "ui_scale_pct": ui_scale_pct,
        "log_visible_lines": snap_log_visible_lines(raw_lines),
        "last_preset": last_preset,
        "preset_manual": preset_manual,
        "settings_open": _as_bool(state.get("settings_open", False), False),
        # v2.5.4: 감시 중 자동 화면 잠금 · 시작 시 위젯 모드는 설정에서 없앴고 항상 고정한다.
        #   예전 gui_state.json 에 auto_lock_on_run=false / start_in_widget_mode=true 가 남아
        #   있어도 무시한다 (항상 자동 잠금 ON · 항상 일반 창으로 시작).
        "auto_lock_on_run": True,
        "minimize_to_widget": _as_bool(state.get("minimize_to_widget", True), True),
        "start_in_widget_mode": False,
        "widget": widget_pos_from_state(state),
    }


class DailyCounter:
    """오늘 자동 접수 건수. 날짜가 바뀌면 자동으로 0으로 초기화하고 gui_state.json 에 저장한다."""

    def __init__(self, state_path: Path = STATE_PATH, today_fn=None):
        self.state_path = Path(state_path)
        self._today_fn = today_fn or _dt.date.today
        self._lock = threading.Lock()
        state = read_state(self.state_path)
        self.date = str(state.get("count_date") or "")
        try:
            self.count = max(0, int(state.get("count") or 0))
        except (TypeError, ValueError):
            self.count = 0
        self.ensure_today()

    def _today(self) -> str:
        result = self._today_fn()
        return result.isoformat() if hasattr(result, "isoformat") else str(result)

    def _save_locked(self) -> None:
        update_state({"count_date": self.date, "count": self.count}, self.state_path)

    def ensure_today(self) -> bool:
        """날짜가 지났으면 0으로 초기화. 실제로 초기화했으면 True."""
        with self._lock:
            today = self._today()
            if self.date == today:
                return False
            self.date = today
            self.count = 0
            self._save_locked()
            return True

    def add(self, n: int = 1) -> int:
        with self._lock:
            today = self._today()
            if self.date != today:
                self.date = today
                self.count = 0
            self.count += max(0, int(n))
            self._save_locked()
            return self.count

    def reset(self) -> int:
        with self._lock:
            self.date = self._today()
            self.count = 0
            self._save_locked()
            return 0


class DailyAppCounts:
    """앱별 오늘 자동 접수 건수 (v2.2 위젯 맨 아래 `배0 쿠0 요0 땡0`).

    gui_state.json 의 app_counts_date · app_counts 에 저장하고, 날짜가 바뀌면 자동으로 0으로 돌린다.
    테스트 모드에서는 엔진이 accept 이벤트를 내지 않으므로 올라가지 않는다.
    """

    def __init__(self, state_path: Path = STATE_PATH, today_fn=None):
        self.state_path = Path(state_path)
        self._today_fn = today_fn or _dt.date.today
        self._lock = threading.Lock()
        state = read_state(self.state_path)
        self.date = str(state.get("app_counts_date") or "")
        self.counts = self._clean(state.get("app_counts"))
        self.ensure_today()

    @staticmethod
    def _zero() -> dict:
        return {key: 0 for key, _label in APP_DEFS}

    @classmethod
    def _clean(cls, raw) -> dict:
        out = cls._zero()
        if isinstance(raw, dict):
            for key, _label in APP_DEFS:
                try:
                    out[key] = max(0, int(raw.get(key) or 0))
                except (TypeError, ValueError):
                    out[key] = 0
        return out

    def _today(self) -> str:
        result = self._today_fn()
        return result.isoformat() if hasattr(result, "isoformat") else str(result)

    def _save_locked(self) -> None:
        update_state({"app_counts_date": self.date, "app_counts": dict(self.counts)},
                     self.state_path)

    def ensure_today(self) -> bool:
        """날짜가 지났으면 0으로 초기화. 실제로 초기화했으면 True."""
        with self._lock:
            today = self._today()
            if self.date == today:
                return False
            self.date = today
            self.counts = self._zero()
            self._save_locked()
            return True

    def add(self, key: str, n: int = 1) -> dict:
        with self._lock:
            today = self._today()
            if self.date != today:
                self.date = today
                self.counts = self._zero()
            if key in self.counts:
                self.counts[key] = max(0, self.counts[key] + max(0, int(n)))
            self._save_locked()
            return dict(self.counts)

    def reset(self) -> dict:
        with self._lock:
            self.date = self._today()
            self.counts = self._zero()
            self._save_locked()
            return dict(self.counts)

    def snapshot(self) -> dict:
        """지금 앱별 건수 사본 (날짜가 지났으면 먼저 0으로 초기화)."""
        with self._lock:
            today = self._today()
            if self.date != today:
                self.date = today
                self.counts = self._zero()
                self._save_locked()
            return dict(self.counts)


# --------------------------------------------------------------------------
# 5) Windows 바로가기 (바탕화면 아이콘 · 시작 시 자동 실행)
#    관리자 권한 없이 [Environment]::GetFolderPath('Desktop'/'Startup') 폴더에
#    주문자동수락.lnk 를 만들고/지운다. PowerShell 스크립트는 UTF-8 BOM .ps1 임시
#    파일로 실행해 한글 경로가 깨지지 않게 한다.
# --------------------------------------------------------------------------
def shortcut_supported() -> bool:
    return os.name == "nt" or sys.platform == "win32"


def ps_single_quote(text) -> str:
    """PowerShell 작은따옴표 문자열 리터럴. 작은따옴표는 '' 로 이스케이프."""
    value = str(text)
    # 줄바꿈이 들어오면 스크립트가 깨지므로 공백으로 바꾼다.
    value = value.replace("\r\n", " ").replace("\r", " ").replace("\n", " ")
    return "'" + value.replace("'", "''") + "'"


def build_shortcut_script(kind: str, folder: str, lnk_name: str = SHORTCUT_NAME,
                          target: str = "", arguments: str = "", working_dir: str = "",
                          icon_path: str = "", description: str = SHORTCUT_DESCRIPTION) -> str:
    """바로가기 만들기/지우기 PowerShell 스크립트를 만든다.

    kind: "create" | "delete" | "check"
    folder: "desktop" | "startup"
    끝에 현재 상태를 'EXISTS' / 'MISSING' 으로 출력한다.
    """
    folder_enum = SHORTCUT_FOLDERS.get(str(folder).lower())
    if folder_enum is None:
        raise ValueError(f"알 수 없는 바로가기 위치: {folder!r}")
    kind = str(kind).lower()
    lines = [
        "$ErrorActionPreference = 'Stop'",
        f"$folder = [Environment]::GetFolderPath({ps_single_quote(folder_enum)})",
        f"$lnkPath = Join-Path $folder {ps_single_quote(lnk_name)}",
    ]
    if kind == "check":
        lines.append(
            "if (Test-Path -LiteralPath $lnkPath) { Write-Output 'EXISTS' } "
            "else { Write-Output 'MISSING' }"
        )
        return "\r\n".join(lines) + "\r\n"
    if kind == "delete":
        lines.append(
            "if (Test-Path -LiteralPath $lnkPath) { Remove-Item -LiteralPath $lnkPath -Force }"
        )
        lines.append(
            "if (Test-Path -LiteralPath $lnkPath) { Write-Output 'EXISTS' } "
            "else { Write-Output 'MISSING' }"
        )
        return "\r\n".join(lines) + "\r\n"
    if kind != "create":
        raise ValueError(f"알 수 없는 바로가기 작업: {kind!r}")
    lines += [
        "$shell = New-Object -ComObject WScript.Shell",
        "$shortcut = $shell.CreateShortcut($lnkPath)",
        f"$shortcut.TargetPath = {ps_single_quote(target)}",
        f"$shortcut.Arguments = {ps_single_quote(arguments)}",
        f"$shortcut.WorkingDirectory = {ps_single_quote(working_dir)}",
        f"$shortcut.IconLocation = {ps_single_quote(icon_path)}",
        f"$shortcut.Description = {ps_single_quote(description)}",
        "$shortcut.Save()",
        "if (Test-Path -LiteralPath $lnkPath) { Write-Output 'EXISTS' } "
        "else { Write-Output 'MISSING' }",
    ]
    return "\r\n".join(lines) + "\r\n"


def build_shortcut_state_script(lnk_name: str = SHORTCUT_NAME) -> str:
    """바탕화면·시작프로그램 폴더에 주문자동수락.lnk 가 있는지 한 번에 확인하는 스크립트."""
    lines = ["$ErrorActionPreference = 'Stop'"]
    for label, enum in (("DESKTOP", "Desktop"), ("STARTUP", "Startup")):
        lines.append(
            f"$p = Join-Path ([Environment]::GetFolderPath({ps_single_quote(enum)})) "
            f"{ps_single_quote(lnk_name)}"
        )
        lines.append(
            f"if (Test-Path -LiteralPath $p) {{ Write-Output '{label}=EXISTS' }} "
            f"else {{ Write-Output '{label}=MISSING' }}"
        )
    return "\r\n".join(lines) + "\r\n"


def parse_shortcut_state(output: str) -> dict:
    text = output or ""
    return {
        "desktop": "DESKTOP=EXISTS" in text,
        "startup": "STARTUP=EXISTS" in text,
    }


def default_powershell_runner(script_text: str, timeout: float = 30.0):
    """UTF-8 BOM .ps1 임시 파일로 PowerShell 실행 → (returncode, stdout, stderr)."""
    ps1 = None
    try:
        fd, ps1 = tempfile.mkstemp(prefix="order_auto_accept_", suffix=".ps1")
        with os.fdopen(fd, "w", encoding="utf-8-sig", newline="\r\n") as fh:
            fh.write(script_text)
        kwargs = {
            "capture_output": True,
            "text": True,
            "encoding": "utf-8",
            "errors": "replace",
            "timeout": timeout,
        }
        if os.name == "nt":
            kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive",
             "-ExecutionPolicy", "Bypass", "-File", ps1],
            **kwargs,
        )
        return proc.returncode, (proc.stdout or ""), (proc.stderr or "")
    except Exception as exc:
        return 1, "", str(exc)
    finally:
        if ps1:
            try:
                os.unlink(ps1)
            except OSError:
                pass


def run_powershell(script_text: str, runner=None, timeout: float = 30.0):
    """PowerShell 스크립트 실행. runner 를 주면 그 함수(script)로 대신 실행한다 (테스트용)."""
    if runner is not None:
        try:
            return runner(script_text)
        except Exception as exc:
            return 1, "", str(exc)
    return default_powershell_runner(script_text, timeout)


def shortcut_python_executable(python_exe=None, which=None, is_windows=None) -> str:
    """바로가기에 넣을 실행 파일: pythonw.exe (없으면 python.exe)."""
    exe = Path(python_exe or sys.executable)
    if is_windows is None:
        is_windows = (os.name == "nt")
    which = which or shutil.which
    name = exe.name.lower()
    if name == "pythonw.exe":
        return str(exe)
    if name == "python.exe":
        sibling = exe.with_name("pythonw.exe")
        if sibling.exists():
            return str(sibling)
        return str(exe)
    if is_windows:
        sibling = exe.with_name("pythonw.exe")
        if sibling.exists():
            return str(sibling)
        found = which("pythonw")
        if found:
            return found
        sibling2 = exe.with_name("python.exe")
        if sibling2.exists():
            return str(sibling2)
    return str(exe)


def shortcut_spec(base_dir: Path | str | None = None, python_exe: str | None = None,
                  which=None, is_windows=None, frozen_exe=None, icon_path=None) -> dict:
    """바로가기 만들기에 필요한 값 묶음.

    v2.5.0: frozen_exe(PyInstaller 로 묶은 주문자동수락.exe)를 주면 그 exe 를 바로
    가리키는 바로가기를 만든다 (파이썬 없이 실행되는 설치본용).
    """
    base = Path(base_dir) if base_dir is not None else BASE_DIR
    icon = Path(icon_path) if icon_path is not None else base / "assets" / "order_auto_accept.ico"
    if frozen_exe:
        exe = Path(frozen_exe)
        return {
            "lnk_name": SHORTCUT_NAME,
            "target": str(exe),
            "arguments": "",
            "working_dir": str(exe.parent),
            "icon_path": f"{icon},0",
        }
    target = shortcut_python_executable(python_exe, which=which, is_windows=is_windows)
    gui = base / "gui.pyw"
    return {
        "lnk_name": SHORTCUT_NAME,
        "target": target,
        "arguments": f'"{gui}"',
        "working_dir": str(base),
        "icon_path": f"{icon},0",
    }


def get_shortcut_state(runner=None, lnk_name: str = SHORTCUT_NAME) -> dict:
    """바탕화면/시작프로그램 폴더의 바로가기 존재 여부를 실제로 확인."""
    rc, out, err = run_powershell(build_shortcut_state_script(lnk_name), runner=runner)
    if rc != 0:
        return {"desktop": False, "startup": False, "ok": False,
                "error": (err or out or f"PowerShell exit code {rc}").strip()}
    state = parse_shortcut_state(out)
    state["ok"] = True
    state["error"] = ""
    return state


def apply_shortcut(folder: str, enabled: bool, spec: dict | None = None,
                   runner=None) -> dict:
    """바로가기 생성(enabled=True)/삭제(False). 반환: {'ok','exists','error'}"""
    if folder not in SHORTCUT_FOLDERS:
        return {"ok": False, "exists": False, "error": "알 수 없는 바로가기 위치"}
    spec = spec or shortcut_spec()
    lnk_name = spec.get("lnk_name") or SHORTCUT_NAME
    if enabled:
        script = build_shortcut_script(
            "create", folder, lnk_name=lnk_name,
            target=spec["target"], arguments=spec["arguments"],
            working_dir=spec["working_dir"], icon_path=spec["icon_path"],
        )
    else:
        script = build_shortcut_script("delete", folder, lnk_name=lnk_name)
    rc, out, err = run_powershell(script, runner=runner)
    exists = "EXISTS" in (out or "")
    ok = (rc == 0) and (exists == bool(enabled))
    error = ""
    if not ok:
        error = (err or out or f"PowerShell exit code {rc}").strip()
    return {"ok": ok, "exists": exists, "error": error}


# --------------------------------------------------------------------------
# 6) 실제 클릭 + 마우스 원위치 복귀
# --------------------------------------------------------------------------
def click_with_optional_restore(pag, x: int, y: int, restore_mouse: bool = True):
    """pyautogui 로 (x, y) 를 클릭한다.

    restore_mouse 가 True 면 클릭 직전에 orig = pag.position() 으로 마우스 위치를 저장해 두고,
    클릭 직후 즉시 그 자리로 되돌린다 (사용자가 마우스를 다시 찾지 않아도 되게).
    반환값: 원위치 복귀만 실패했을 때 그 안내 문자열(클릭 자체는 성공), 정상이면 None.
    """
    origin = None
    if restore_mouse:
        pos = pag.position()
        origin = (int(pos[0]), int(pos[1]))
    try:
        pag.moveTo(x, y, duration=0.03)
        pag.click()
    except BaseException:
        if origin is not None:
            try:
                pag.moveTo(origin[0], origin[1], duration=0)
            except Exception:
                pass
        raise
    if origin is not None:
        try:
            pag.moveTo(origin[0], origin[1], duration=0)
        except Exception as exc:
            return f"마우스 원위치 복귀 실패: {exc}"
    return None


def is_same_button(x1, y1, x2, y2, tolerance: int = REMATCH_TOLERANCE_PX) -> bool:
    try:
        return abs(int(x1) - int(x2)) <= tolerance and abs(int(y1) - int(y2)) <= tolerance
    except (TypeError, ValueError):
        return False


# --------------------------------------------------------------------------
# 7) 감시 엔진 (main.py 와 같은 규칙 + 초기 대기 후 재확인 + 미니 창 마스킹)
# --------------------------------------------------------------------------
def append_log_line(log_path: Path, text: str) -> None:
    try:
        log_path = Path(log_path)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y-%m-%d %H:%M:%S")
        with open(log_path, "a", encoding="utf-8") as fh:
            fh.write(f"{stamp} {text}\n")
    except OSError:
        pass


class WatchEngine:
    """main.py 와 같은 규칙으로 화면을 주기적으로 확인하고, 버튼을 찾으면 클릭/기록한다.

    · 버튼을 처음 본 뒤 initial_click_delay_sec 만큼 기다렸다가(대기 중) 화면을 새로 찍어
      한 번 더 확인해서, 같은 자리에 그대로 있을 때만 클릭합니다.
    · v2.5.1: 자기 영역 마스킹(exclude_rects · window_rect)을 하지 않습니다. 화면을 찍은
      그대로(검게 지우지 않고) 버튼 사진을 찾습니다. window_rect · exclude_rects 는 예전
      코드·테스트 호환용으로 이름만 남아 있고 매칭에 쓰지 않습니다.
    GUI 스레드와 분리된 스레드에서 돌며, 결과는 on_event(kind, **data) 로 알린다.
    """

    def __init__(self, core, config_path: Path = CONFIG_PATH, templates_dir: Path = TEMPLATES_DIR,
                 log_path: Path = LOG_PATH, on_event=None, counter: DailyCounter | None = None):
        self.core = core
        self.config_path = Path(config_path)
        self.templates_dir = Path(templates_dir)
        self.log_path = Path(log_path)
        self.on_event = on_event or (lambda kind, **data: None)
        self.counter = counter
        self._lock = threading.RLock()
        self.paused = True
        self.stop_requested = False
        self.dry_run = True
        self.restore_mouse = True
        self.initial_click_delay_sec = float(DEFAULT_COMMON["initial_click_delay_sec"])
        self.match_scales = None  # v2.1 멀티스케일 — None 이면 1.0 배율만
        self.apps = []
        self.last_scan = {}
        self.last_action = {}
        self.pending = {}
        # v2.5.1: 자기 영역 마스킹 완전 폐지 — 아래 둘은 옛 코드·테스트 호환용 이름일 뿐,
        #   매칭(감시)에는 전혀 쓰지 않는다 (window_rect 를 만들어 두어도 무시).
        self.window_rect = None  # (안 씀 · v2 호환 이름)
        self.exclude_rects = []  # (안 씀 · 항상 빈 목록)
        self.last_error = ""
        # v2.4: 우리가 마지막으로 자동 클릭한 시각(monotonic) — 미사용 자동 잠금에서
        # 사람 움직임으로 치지 않기 위해 GUI 가 읽는다.
        self.last_auto_click_at = None
        self._thread = None

    # ----- 화면 캡처에서 제외할 영역 (v2.5.1: 완전 폐지 — 항상 없음) -----
    def set_exclude_rects(self, rects) -> None:
        """v2.5.1 — 자기 영역 마스킹 완전 폐지: 무엇을 넘겨도 제외 영역은 항상 비어 있다.

        예전(v2.2~v2.5.0)에는 메인 창·미니 위젯의 사각형을 넘겨 그 자리를 화면에서 검게
        지웠다. 그런데 2027-01-01 실전에서 미니 위젯 위에 배민 신규주문 팝업이 겹쳐 뜨자
        위젯 자리가 통째로 검게 지워져 팝업 버튼([제안시간 8분 접수])까지 못 찾았다.
        "어떤 사장님은 그 자리에 놓고 싶어 할 수도 있다"는 판단으로 마스킹 자체를 없앴다.
        이 함수는 옛 호출부(gui.pyw · 테스트)와의 호환용으로 이름만 남긴다 — 아무 일도 없다.
        """
        with self._lock:
            self.exclude_rects = []

    def _current_exclude_rects(self) -> list:
        """v2.5.1 — 감시에서 제외(마스킹)할 영역은 항상 없다 (window_rect 도 쓰지 않는다)."""
        return []

    # ----- 설정/템플릿 다시 읽기 -----
    @staticmethod
    def _read_scales(core, cfg: dict):
        """config.json 의 multiscale 설정을 main.py 함수로 해석한다 (구버전이면 None).

        main.py 에 get_multiscale_settings 가 없으면(v1) None → 예전처럼 1.0 배율만 검사합니다.
        """
        getter = getattr(core, "get_multiscale_settings", None)
        if not callable(getter):
            return None
        try:
            settings = getter(cfg)
        except Exception:
            return None
        if not isinstance(settings, dict) or not settings.get("enabled", True):
            return None
        scales = settings.get("scales") or None
        return list(scales) if scales else None

    def reload(self) -> bool:
        core = self.core
        try:
            cfg = core.load_json_config(self.config_path)
        except Exception as exc:
            self.last_error = str(exc)
            self._emit("notice", level="error", text="config.json 오류 — 메모장 확인")
            return False
        self.dry_run = get_dry_run(cfg)
        self.restore_mouse = get_restore_mouse(cfg)
        self.initial_click_delay_sec = float(get_common_settings(cfg)["initial_click_delay_sec"])
        self.match_scales = self._read_scales(core, cfg)
        try:
            settings = core.build_app_settings(cfg)
        except Exception as exc:
            self.last_error = str(exc)
            self._emit("notice", level="error", text="설정 해석 실패 — config.json 확인")
            return False
        with self._lock:
            for app in settings:
                # v2.4: config.json 에 슬라이더 범위 밖 값이 있으면 로드할 때 안전하게 클램프
                try:
                    app.cooldown_sec = round(clamp_float(
                        getattr(app, "cooldown_sec", DEFAULT_COMMON["cooldown_sec"]),
                        DEFAULT_COMMON["cooldown_sec"], COOLDOWN_RANGE[0], COOLDOWN_RANGE[1]), 2)
                except Exception:
                    pass
                try:
                    app.scan_interval_sec = round(clamp_float(
                        getattr(app, "scan_interval_sec", DEFAULT_COMMON["scan_interval_sec"]),
                        DEFAULT_COMMON["scan_interval_sec"], SCAN_RANGE[0], SCAN_RANGE[1]), 2)
                except Exception:
                    pass
                try:
                    app.initial_click_delay_sec = round(clamp_float(
                        getattr(app, "initial_click_delay_sec", DEFAULT_COMMON["initial_click_delay_sec"]),
                        DEFAULT_COMMON["initial_click_delay_sec"], DELAY_RANGE[0], DELAY_RANGE[1]), 2)
                except Exception:
                    pass
                app.templates = []
                if app.enabled:
                    app.templates = load_app_templates(core, self.templates_dir, app.key)
            self.apps = settings
            active_keys = {a.key for a in settings if a.enabled and a.templates}
            self.last_scan = {k: v for k, v in self.last_scan.items() if k in active_keys}
            self.last_action = {k: v for k, v in self.last_action.items() if k[0] in active_keys}
            self.pending = {k: v for k, v in self.pending.items() if k[0] in active_keys}
        self.last_error = ""
        return True

    # ----- 시작/정지 -----
    def start(self) -> None:
        if self._thread is not None and self._thread.is_alive():
            return
        self.stop_requested = False
        self._thread = threading.Thread(target=self._run, name="auto-accept-watch", daemon=True)
        self._thread.start()

    def stop(self, timeout: float = 2.0) -> None:
        self.stop_requested = True
        thread = self._thread
        if thread is not None and thread.is_alive() and thread is not threading.current_thread():
            thread.join(timeout=timeout)

    def set_paused(self, paused: bool) -> None:
        self.paused = bool(paused)
        if self.paused:
            with self._lock:
                self.pending.clear()

    def _emit(self, kind: str, **data) -> None:
        try:
            self.on_event(kind, **data)
        except Exception:
            pass

    def _log(self, text: str) -> None:
        append_log_line(self.log_path, text)

    # ----- 화면 캡처 + 매칭 (미니 창·위젯 영역 제외) -----
    def _capture_gray(self):
        core = self.core
        cv2 = getattr(core, "cv2", None)
        np = getattr(core, "np", None)
        pag = getattr(core, "pyautogui", None)
        shot = pag.screenshot()
        # v2.5.1: 화면을 찍은 그대로 쓴다 — 자기 영역을 검게 지우는 mask_rect 호출 없음.
        return cv2.cvtColor(np.asarray(shot.convert("RGB")), cv2.COLOR_RGB2GRAY)

    def _find(self, screen_gray, template_gray, confidence):
        core = self.core
        scales = getattr(self, "match_scales", None)
        # v2.5.1: exclude_rects 를 넘기지 않는다 (자기 영역 무시 폐지).
        if scales:
            try:
                return core.find_match(screen_gray, template_gray, confidence, scales=scales)
            except TypeError:
                pass  # 구버전 main.py(scales 인자 없음) 호환
        return core.find_match(screen_gray, template_gray, confidence)

    # ----- 대기/주기 계산 -----
    def _is_due(self, app, now: float) -> bool:
        if now - self.last_scan.get(app.key, float("-inf")) >= app.scan_interval_sec:
            return True
        with self._lock:
            for (pending_key, _name), item in self.pending.items():
                if pending_key == app.key and item["deadline"] <= now:
                    return True
        return False

    def _next_due(self, apps, now: float) -> float:
        candidates = [self.last_scan.get(a.key, float("-inf")) + a.scan_interval_sec for a in apps]
        with self._lock:
            candidates += [item["deadline"] for item in self.pending.values()]
        try:
            return min(candidates)
        except ValueError:
            return now + 0.05

    # ----- 실제 동작 (대기·재확인이 끝난 뒤에만 부른다) -----
    def _act(self, app, tpl, score, x, y, dry_run, restore_mouse, pag, fail_exc) -> None:
        key = (app.key, tpl.name)
        self.last_action[key] = time.monotonic()
        if dry_run:
            self._log(
                f"감지(테스트모드,클릭안함) app={app.label} image={tpl.name} "
                f"confidence={score:.2f} pos=({x},{y})"
            )
            self._emit("detect", label=app.label, image=tpl.name, score=float(score))
            return
        try:
            restore_error = click_with_optional_restore(pag, x, y, restore_mouse)
        except BaseException as exc:
            # 클릭 실패도 실제 입력이 있었을 수 있으니 시각을 남긴다
            self.last_auto_click_at = time.monotonic()
            if fail_exc is not None and isinstance(exc, fail_exc):
                raise
            self._log(
                f"클릭실패 app={app.label} image={tpl.name} "
                f"confidence={score:.2f} pos=({x},{y}) error={exc}"
            )
            self._emit("click_fail", label=app.label, image=tpl.name)
            return
        # v2.4: 우리가 일으킨 마우스 입력 시각 (사람 입력과 구분하기 위함)
        self.last_auto_click_at = time.monotonic()
        count = self.counter.add(1) if self.counter is not None else None
        self._log(
            f"클릭 app={app.label} image={tpl.name} "
            f"confidence={score:.2f} pos=({x},{y})"
        )
        self._emit(
            "accept", label=app.label, image=tpl.name, score=float(score),
            x=x, y=y, count=count, restore_error=restore_error, app_key=app.key,
        )

    # ----- 감시 반복 -----
    def _run(self) -> None:
        core = self.core
        pag = getattr(core, "pyautogui", None)
        np = getattr(core, "np", None)
        cv2 = getattr(core, "cv2", None)
        if pag is None or np is None or cv2 is None or not hasattr(core, "find_match"):
            self.paused = True
            self._emit("notice", level="error", text="패키지 없음 — 프로그램을 다시 설치해 주세요")
            return
        try:
            pag.FAILSAFE = True  # 마우스를 화면 왼쪽 위 모서리로 옮기면 즉시 중단
            pag.PAUSE = 0.05
        except Exception:
            pass
        fail_exc = getattr(pag, "FailSafeException", None)
        self._emit("started")
        try:
            while not self.stop_requested:
                if self.paused:
                    time.sleep(0.05)
                    continue
                with self._lock:
                    apps = [a for a in self.apps if a.enabled and a.templates]
                    dry_run = self.dry_run
                    restore_mouse = self.restore_mouse
                    delay_sec = float(self.initial_click_delay_sec)
                if not apps:
                    time.sleep(0.1)
                    continue
                now = time.monotonic()
                due = [a for a in apps if self._is_due(a, now)]
                if not due:
                    next_due = self._next_due(apps, now)
                    time.sleep(max(0.01, min(0.05, next_due - now)))
                    continue
                try:
                    screen_gray = self._capture_gray()
                except Exception as exc:
                    self._log(f"화면 캡처 실패: {exc}")
                    self._emit("notice", level="error", text="화면 캡처 실패 — 잠시 후 재시도")
                    time.sleep(1.0)
                    continue

                for app in due:
                    self.last_scan[app.key] = now
                    if self.paused or self.stop_requested:
                        break
                    for tpl in app.templates:
                        if self.paused or self.stop_requested:
                            break
                        key = (app.key, tpl.name)
                        with self._lock:
                            item = self.pending.get(key)

                        if item is not None:
                            if now < item["deadline"]:
                                continue
                            # 대기 끝 → 방금 찍은 새 화면으로 한 번 더 확인
                            with self._lock:
                                self.pending.pop(key, None)
                            again = self._find(screen_gray, tpl.gray, app.confidence)
                            if again is None:
                                self._log(f"대기후 사라짐(클릭안함) app={app.label} image={tpl.name}")
                                self._emit("cancelled", label=app.label, image=tpl.name)
                                continue
                            score2, x2, y2 = again
                            if not is_same_button(item["x"], item["y"], x2, y2):
                                self._log(
                                    f"대기후 위치변경(클릭안함) app={app.label} image={tpl.name} "
                                    f"before=({item['x']},{item['y']}) after=({x2},{y2})"
                                )
                                self._emit("cancelled", label=app.label, image=tpl.name, moved=True)
                                continue
                            self._act(app, tpl, score2, x2, y2, dry_run, restore_mouse, pag, fail_exc)
                            continue

                        found = self._find(screen_gray, tpl.gray, app.confidence)
                        if found is None:
                            continue
                        score, x, y = found
                        previous = self.last_action.get(key)
                        if previous is not None and (now - previous) < app.cooldown_sec:
                            continue

                        if delay_sec <= 0:
                            self._act(app, tpl, score, x, y, dry_run, restore_mouse, pag, fail_exc)
                            continue

                        with self._lock:
                            self.pending[key] = {
                                "deadline": now + delay_sec,
                                "x": int(x), "y": int(y), "score": float(score), "created": now,
                            }
                        self._log(
                            f"감지대기 app={app.label} image={tpl.name} confidence={score:.2f} "
                            f"pos=({x},{y}) delay={delay_sec:.1f}"
                        )
                        self._emit("pending", label=app.label, image=tpl.name,
                                   score=float(score), delay=delay_sec)
        except BaseException as exc:
            if fail_exc is not None and isinstance(exc, fail_exc):
                self.paused = True
                self._log("긴급 중단 (FAILSAFE)")
                self._emit("failsafe")
            elif isinstance(exc, KeyboardInterrupt):
                pass
            else:
                self._log(f"감시 중 오류: {exc}")
                self._emit("notice", level="error", text="감시 중 오류 — 기록 확인")
        finally:
            self._emit("stopped")


# --------------------------------------------------------------------------
# 8) 미니 창 테마 (파란색 없음!)
# --------------------------------------------------------------------------
PALETTES = {
    "dark": {
        "window": "#15171C",
        "card": "#1F232B",
        "card_border": "#2E3340",
        "inset": "#171A20",
        "text": "#F5F3EE",
        "text_dim": "#B0ACA4",
        "text_faint": "#7E7A73",
        "emerald": "#12B886",
        "emerald_hover": "#0E9E73",
        "emerald_text": "#042018",
        "amber": "#F0A020",
        "amber_hover": "#D88A12",
        "amber_text": "#241500",
        "coral": "#EE6A55",
        "coral_hover": "#D6553F",
        "coral_text": "#2B0B06",
        "secondary": "#2C313C",
        "secondary_hover": "#3A4150",
        "secondary_fg": "#E8E5DF",
        "switch_on": "#12B886",
        "switch_off": "#3C424E",
        "knob": "#FFFFFF",
        "badge_neutral": "#4B505A",
        "badge_neutral_text": "#F1EFEA",
        "badge_neutral_dot": "#C9CDD6",
        # v2.3.1 상태 배지: 감시 중 = 초록 점 / 일시정지 = 빨간 점 / 테스트 = 앰버 점
        "badge_live_bg": "#123A2C",
        "badge_live_dot": "#22C55E",
        "badge_live_text": "#E7FBEF",
        "badge_paused_bg": "#3E1B1B",
        "badge_paused_dot": "#EF4444",
        "badge_paused_text": "#FDE4E4",
        "badge_test_bg": "#3D2B0B",
        "badge_test_dot": "#F5A623",
        "badge_test_text": "#FDE6B0",
        # v2.3.1 [설정 열기/접기] 버튼 — 눈에 띄게
        "settings_btn_bg": "#253B33",
        "settings_btn_hover": "#2F4C41",
        "settings_btn_fg": "#F8FAFC",
        "settings_btn_border": "#34D399",
        "slider_track": "#353B47",
        "log_accept": "#7DE7C1",
        "log_test": "#FBD15B",
        "log_error": "#FF9C8B",
        "log_info": "#B0ACA4",
        "scroll_trough": "#1B1F27",
        "scroll_thumb": "#3A4150",
        "scroll_active": "#4A5262",
        # v2.4.2: 잠금 중 비활성 버튼 글씨 — 배경에 맞춰 또렷하게 (disabled_text_color)
        "disabled_on_color": "#F5F3EE",     # 진한 색 버튼(초록·주황·골드·보라) 위 → 밝은 연아이보리
        "disabled_on_dark": "#9AA1AC",      # 어두운 표면(다크 모드 secondary) 위 → 읽히는 회백색
        "disabled_on_surface": "#9AA1AC",   # 밝은 표면 위 (다크 모드에는 흰 표면이 없다)
    },
    "light": {
        "window": "#F4F0E9",
        "card": "#FFFFFF",
        "card_border": "#E5DFD4",
        "inset": "#F7F4EE",
        "text": "#1F1C18",
        # v2.4.2: 라이트 모드 회색 글씨 가독성 — 흰 배경에서도 또렷한 진한 진회색
        "text_dim": "#3B3835",
        "text_faint": "#52504C",
        "emerald": "#0E9C72",
        "emerald_hover": "#0B845F",
        "emerald_text": "#FFFFFF",
        "amber": "#C97A05",
        "amber_hover": "#AD6904",
        "amber_text": "#FFFFFF",
        "coral": "#D0503A",
        "coral_hover": "#B5432F",
        "coral_text": "#FFFFFF",
        "secondary": "#ECE6DC",
        "secondary_hover": "#DDD5C8",
        "secondary_fg": "#2B2722",
        "switch_on": "#0E9C72",
        "switch_off": "#C9C2B6",
        "knob": "#FFFFFF",
        "badge_neutral": "#77736B",
        "badge_neutral_text": "#FFFFFF",
        "badge_neutral_dot": "#F1EFEA",
        # v2.3.1 상태 배지: 라이트 모드도 같은 또렷한 색 (감시 중 초록 점 / 일시정지 빨간 점 / 테스트 앰버 점)
        "badge_live_bg": "#123A2C",
        "badge_live_dot": "#22C55E",
        "badge_live_text": "#E7FBEF",
        "badge_paused_bg": "#3E1B1B",
        "badge_paused_dot": "#EF4444",
        "badge_paused_text": "#FDE4E4",
        "badge_test_bg": "#3D2B0B",
        "badge_test_dot": "#F5A623",
        "badge_test_text": "#FDE6B0",
        # v2.3.1 [설정 열기/접기] 버튼 — 밝은 바탕에서도 또렷하게
        "settings_btn_bg": "#E4F5EC",
        "settings_btn_hover": "#D2EEE0",
        "settings_btn_fg": "#111827",
        "settings_btn_border": "#0E9C72",
        "slider_track": "#DED7CB",
        "log_accept": "#0B7A59",
        "log_test": "#A7650A",
        "log_error": "#B03A26",
        "log_info": "#52504C",
        "scroll_trough": "#EFEAE1",
        "scroll_thumb": "#CFC7BA",
        "scroll_active": "#B8AE9F",
        # v2.4.2: 잠금 중 비활성 버튼 글씨 — 진한 색 버튼 위에는 선명한 흰색, 흰/연회색 표면 위에는 진한 회색
        "disabled_on_color": "#FFFFFF",     # 진한 색 버튼(초록·주황·골드·보라) 위 → 흰색
        "disabled_on_dark": "#E5E7EB",      # 어두운 표면 위 → 밝은 회색
        "disabled_on_surface": "#52504C",   # 흰/연회색 표면 위 → 진한 회색
    },
}


def _relative_luminance(color):
    """'#RRGGBB' 색의 상대 휘도 (0=검정 ~ 1=흰색). 형식이 틀리면 None."""
    try:
        text = str(color).strip().lstrip("#")
        if len(text) != 6:
            return None
        r, g, b = (int(text[i:i + 2], 16) / 255.0 for i in (0, 2, 4))

        def _lin(c):
            return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

        return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)
    except Exception:
        return None


def _color_saturation(color):
    """'#RRGGBB' 색의 채도(0~1 · 가장 밝은 채널 기준). 초록·주황·골드·보라 같은 진한 색 판별용."""
    try:
        text = str(color).strip().lstrip("#")
        if len(text) != 6:
            return 0.0
        r, g, b = (int(text[i:i + 2], 16) for i in (0, 2, 4))
        mx, mn = max(r, g, b), min(r, g, b)
        return 0.0 if mx <= 0 else (mx - mn) / float(mx)
    except Exception:
        return 0.0


def disabled_text_color(bg, pal=None) -> str:
    """잠금 등으로 비활성된 버튼 글씨 색 — 버튼 배경(bg)에 따라 또렷하게 읽히는 색을 고른다 (v2.4.2).

    · 진한 색 버튼(일시정지 초록 · 바쁜 매장 주황 · 기본 권장 골드 · 안정형 보라 등
      채도 높은 배경) → 선명한 밝은 흰색/연아이보리
    · 어두운 표면(다크 모드의 secondary 등) → 읽히는 회백색
    · 흰/연회색 표면(라이트 모드의 secondary 등) → 진한 회색
    """
    p = pal or PALETTES["dark"]
    fallback = p.get("disabled_on_surface", p.get("text_faint", "#52504C"))
    if not bg:
        return fallback
    if _color_saturation(bg) >= 0.45:
        return p.get("disabled_on_color", "#F5F3EE")
    lum = _relative_luminance(bg)
    if lum is None:
        return fallback
    if lum < 0.40:
        return p.get("disabled_on_dark", fallback)
    return fallback


def _pick_font_family(tkfont_mod, root) -> str:
    try:
        fams = set(tkfont_mod.families(root))
    except Exception:
        return "TkDefaultFont"
    for name in ("Malgun Gothic", "맑은 고딕", "Segoe UI", "Apple SD Gothic Neo",
                 "Noto Sans CJK KR", "Noto Sans KR", "DejaVu Sans", "Arial"):
        if name in fams:
            return name
    return "TkDefaultFont"


def _pick_mono_family(tkfont_mod, root) -> str:
    try:
        fams = set(tkfont_mod.families(root))
    except Exception:
        return "TkFixedFont"
    for name in ("Consolas", "D2Coding", "Menlo", "DejaVu Sans Mono", "Courier New"):
        if name in fams:
            return name
    return "TkFixedFont"


def _pick_emoji_family(tkfont_mod, root):
    try:
        fams = set(tkfont_mod.families(root))
    except Exception:
        return None
    for name in ("Segoe UI Emoji", "Apple Color Emoji", "Noto Color Emoji"):
        if name in fams:
            return name
    return None


def _define_widget_classes(tkmod, tkfont_mod):
    """tkinter 가 준비된 뒤에만 만들어지는 스위치·배지·슬라이더 위젯."""

    class ToggleSwitch(tkmod.Canvas):
        """알약 모양 토글 스위치 (파란색 없음: 켜짐=에메랄드)."""

        def __init__(self, master, value=False, command=None, pal=None, width=40, height=20):
            pal = pal or PALETTES["dark"]
            super().__init__(master, width=width, height=height, bg=pal["card"],
                             highlightthickness=0, bd=0, cursor="hand2")
            self._sw, self._sh = width, height
            self._value = bool(value)
            self._command = command
            self._pal = pal
            self._locked = False  # 화면 잠금 중에는 클릭해도 바뀌지 않는다
            self.bind("<Button-1>", self._toggle)
            self._draw()

        def _draw(self):
            w, h = self._sw, self._sh
            r = h / 2.0
            self.delete("all")
            track = self._pal["switch_on"] if self._value else self._pal["switch_off"]
            self.create_line(r, h / 2.0, w - r, h / 2.0, width=h, fill=track, capstyle="round")
            cx = (w - r) if self._value else r
            pad = 3
            self.create_oval(cx - r + pad, pad, cx + r - pad, h - pad,
                             fill=self._pal["knob"], outline="")

        def _toggle(self, _event=None):
            if self._locked:
                return
            self._value = not self._value
            self._draw()
            if self._command is not None:
                self._command(self._value)

        def set_locked(self, locked: bool):
            """화면 잠금 상태 — 잠겨 있으면 클릭(_toggle)을 무시한다."""
            self._locked = bool(locked)

        def is_locked(self) -> bool:
            return bool(getattr(self, "_locked", False))

        def set(self, value):
            self._value = bool(value)
            self._draw()

        def get(self):
            return self._value

    class StatusBadge(tkmod.Canvas):
        """알약 모양 상태 배지 (글자 왼쪽에 색 있는 점).

        v2.3.1: 점을 글자('● ')와 분리해 따로 그린다 — 감시 중 = 초록 점 / 일시정지 =
        빨간 점 / 테스트 = 앰버 점 으로 배지 배경·글자색과 상관없이 또렷하게 보인다.
        """

        def __init__(self, master, pal, font, scale: float = 1.0):
            self._scale = 1.0
            try:
                self._scale = max(1.0, float(scale))
            except (TypeError, ValueError):
                self._scale = 1.0
            h = max(18, int(round(24 * self._scale)))
            super().__init__(master, width=max(60, int(round(80 * self._scale))), height=h,
                             bg=pal["card"], highlightthickness=0, bd=0)
            self._pal = pal
            self._font = font
            self._h = h
            self._text = ""
            self._bg = pal["badge_neutral"]
            self._fg = pal["badge_neutral_text"]
            self._dot = pal.get("badge_neutral_dot")
            self._dot_gap = max(6, int(round(BADGE_DOT_GAP_PX * self._scale)))
            self._dot_right = None
            self._text_left = None
            self._meter = None
            try:
                self._meter = tkfont_mod.Font(font=font)
            except Exception:
                self._meter = None

        def set(self, text, bg, fg, dot=None):
            label = str(text or "")
            if label.startswith("●"):
                label = label.lstrip("●").strip()
            self._text, self._bg, self._fg = label, bg, fg
            self._dot = dot if dot is not None else self._pal.get("badge_neutral_dot")
            h = self._h
            r = h / 2.0
            dr = max(3, int(round(h * 0.20)))
            cx = int(round(h * 0.34))
            # v2.3.2: 점과 글자 사이를 시원하게 띄운다 — 점 오른쪽 끝 + px(7) 뒤에 글자가 시작
            gap = max(6, int(round(BADGE_DOT_GAP_PX * self._scale)))
            left = int(round(cx + dr + gap))
            right = int(round(h * 0.44))
            self._dot_gap = gap
            self._dot_right = cx + dr
            self._text_left = left
            try:
                text_w = (self._meter.measure(label) if self._meter is not None
                          else len(label) * 14)
            except Exception:
                text_w = len(label) * 14
            width = max(int(left + text_w + right), int(round(h * 2.2)), 28)
            self.configure(width=width, height=h)
            self.delete("all")
            self.create_line(r, h / 2.0, width - r, h / 2.0, width=h, fill=bg, capstyle="round")
            if self._dot:
                self.create_oval(cx - dr, h / 2.0 - dr, cx + dr, h / 2.0 + dr,
                                 fill=self._dot, outline="")
            self.create_text(left, h / 2.0, text=label, fill=fg, font=self._font,
                             anchor="w")

        def get_text_left(self):
            """글자가 시작하는 x 좌표 (테스트용)."""
            return self._text_left

        def get_dot_right(self):
            """점의 오른쪽 끝 x 좌표 (테스트용)."""
            return self._dot_right

        def get_dot_gap(self):
            return self._dot_gap

        def get_text(self):
            return f"● {self._text}" if self._text else ""

        def get_dot_color(self):
            return self._dot

    class Slider(tkmod.Canvas):
        """가로 드래그 슬라이더 (모든 시간·일치율 조절에 같은 모양으로 사용)."""

        def __init__(self, master, from_, to, step, value, command=None, pal=None,
                     width=200, height=24, fill=None, bg=None):
            pal = pal or PALETTES["dark"]
            super().__init__(master, width=width, height=height, bg=bg or pal["card"],
                             highlightthickness=0, bd=0, cursor="hand2")
            self._lo = float(from_)
            self._hi = float(to)
            self._step = float(step)
            self._decimals = self._decimals_for(step)
            self._value = self._snap(float(value))
            self._command = command
            self._pal = pal
            self._fill = fill or pal["amber"]
            self._sw = int(width)
            self._sh = int(height)
            self._drag = False
            self._locked = False  # 화면 잠금 중에는 드래그해도 값이 바뀌지 않는다
            self.bind("<Button-1>", self._on_press)
            self.bind("<B1-Motion>", self._on_drag)
            self.bind("<ButtonRelease-1>", self._on_release)
            self.bind("<Configure>", self._on_configure)
            self._draw()

        @staticmethod
        def _decimals_for(step) -> int:
            text = f"{float(step):.4f}".rstrip("0")
            return len(text.split(".")[1]) if "." in text else 0

        def _snap(self, value) -> float:
            lo, hi, step = self._lo, self._hi, self._step
            try:
                v = float(value)
            except (TypeError, ValueError):
                v = lo
            v = max(lo, min(hi, v))
            if step > 0:
                v = lo + round((v - lo) / step) * step
            v = max(lo, min(hi, v))
            return round(v, self._decimals + 2)

        def _width(self) -> int:
            try:
                w = int(self.winfo_width())
            except Exception:
                w = 0
            if w <= 1:
                w = self._sw
            return max(w, 40)

        def _pad(self) -> int:
            return 8

        def _value_to_x(self, value) -> float:
            w = self._width()
            pad = self._pad()
            frac = 0.0 if self._hi <= self._lo else (value - self._lo) / (self._hi - self._lo)
            return pad + frac * (w - 2 * pad)

        def _x_to_value(self, x) -> float:
            w = self._width()
            pad = self._pad()
            frac = (float(x) - pad) / max(1.0, (w - 2 * pad))
            frac = max(0.0, min(1.0, frac))
            return self._snap(self._lo + frac * (self._hi - self._lo))

        def _draw(self):
            w, h = self._width(), self._sh
            cy = h / 2.0
            pad = self._pad()
            self.delete("all")
            self.create_line(pad, cy, w - pad, cy, width=6, fill=self._pal["slider_track"],
                             capstyle="round")
            cx = self._value_to_x(self._value)
            if cx > pad + 1:
                self.create_line(pad, cy, cx, cy, width=6, fill=self._fill, capstyle="round")
            r = 8
            self.create_oval(cx - r, cy - r, cx + r, cy + r,
                             fill=self._pal["knob"], outline=self._fill, width=3)

        def _on_press(self, event):
            if self._locked:
                return
            self._drag = True
            self._set_from_x(event.x, final=False)

        def _on_drag(self, event):
            if self._locked or not self._drag:
                return
            self._set_from_x(event.x, final=False)

        def _on_release(self, event):
            if self._locked:
                self._drag = False
                return
            if not self._drag:
                return
            self._drag = False
            self._set_from_x(event.x, final=True)

        def set_locked(self, locked: bool):
            """화면 잠금 상태 — 잠겨 있으면 드래그를 무시한다."""
            self._locked = bool(locked)
            if self._locked:
                self._drag = False

        def is_locked(self) -> bool:
            return bool(getattr(self, "_locked", False))

        def _on_configure(self, _event=None):
            self._draw()

        def _set_from_x(self, x, final: bool):
            value = self._x_to_value(x)
            changed = abs(value - self._value) > 1e-9
            self._value = value
            self._draw()
            if self._command is not None and (changed or final):
                self._command(value, final)

        def set(self, value, emit: bool = False):
            self._value = self._snap(float(value))
            self._draw()
            if emit and self._command is not None:
                self._command(self._value, True)

        def get(self):
            return self._value

    return ToggleSwitch, StatusBadge, Slider


class _Event:
    """슬라이더 드래그 테스트용 이벤트 객체."""

    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y


# --------------------------------------------------------------------------
# 8.5) 바탕화면 미니 위젯 (v2.2)
# --------------------------------------------------------------------------
def _dim_color(color: str, factor: float = 0.38) -> str:
    """상태등 깜빡임용 — 색을 어둡게 (파란색이 되지 않게 각 채널을 같은 비율로 줄인다)."""
    try:
        text = str(color).lstrip("#")
        r = int(text[0:2], 16)
        g = int(text[2:4], 16)
        b = int(text[4:6], 16)
        return "#{:02X}{:02X}{:02X}".format(int(r * factor), int(g * factor), int(b * factor))
    except Exception:
        return "#3A3D42"


def _rounded_points(x0, y0, x1, y1, r):
    """둥근 사각형 캔버스 폴리곤(smooth=True)용 점 목록."""
    r = max(0.0, min(float(r), (x1 - x0) / 2.0, (y1 - y0) / 2.0))
    return [
        x0 + r, y0, x1 - r, y0, x1, y0, x1, y0 + r,
        x1, y1 - r, x1, y1, x1 - r, y1, x0 + r, y1,
        x0, y1, x0, y1 - r, x0, y0 + r, x0, y0,
    ]


class FloatingWidget:
    """바탕화면 작업표시줄 위에 떠 있는 작은 카드형 위젯 (v2.2).

    · overrideredirect(True) + -topmost — 타이틀바 없는 둥근 차콜 카드 (파란색 없음)
    · 맨 위: 깜빡이는 상태등(700ms) + 상태 글자(감시 중 / 테스트 / 일시정지) + 잠금 표시
    · 가운데: 오늘 자동 접수 건수 (예: 오늘 3건)
    · 맨 아래: 앱별 오늘 건수 (배0 쿠0 요0 땡0)
    · 끌어서 옮기기(위치 콜백 → gui_state.json 저장), 짧게 클릭/더블클릭 → 메인 창 복원
    · tkinter 내부 변수(_w)는 절대 사용하지 않는다 (TclError 예방)
    """

    def __init__(self, master, pal=None, font_family="TkDefaultFont", scale: float = 1.0,
                 on_click=None, on_move=None, screen_size=None):
        self.master = master
        self.pal = dict(pal or WIDGET_PALETTE)
        self._font_family = font_family or "TkDefaultFont"
        try:
            self._scale = max(1.0, float(scale))
        except (TypeError, ValueError):
            self._scale = 1.0
        self.w = max(96, int(round(WIDGET_W * self._scale)))
        self.h = max(60, int(round(WIDGET_H * self._scale)))
        self._on_click = on_click
        self._on_move = on_move
        self._screen_size_fn = screen_size
        self._visible = False
        self._x = 0
        self._y = 0
        self.status = "paused"        # live(감시 중) / test(테스트) / paused(일시정지)
        self.count = 0
        self.app_counts = {key: 0 for key, _label in APP_DEFS}
        self.locked = False
        self._blink_job = None
        self._blink_on = True
        self._dot_id = None
        self._dot_fill_color = self.pal["grey"]
        self._dragging = False
        self._drag_moved = False
        self._drag_start = None
        self._drag_origin = None
        self._press_time = 0.0
        self._transparent = False
        self.win = None
        self.canvas = None

        if tk is None:
            return
        try:
            self.win = tk.Toplevel(master)
        except Exception:
            self.win = None
            return
        try:
            self.win.withdraw()
        except Exception:
            pass
        try:
            self.win.overrideredirect(True)
        except Exception:
            pass
        try:
            self.win.attributes("-topmost", True)
        except Exception:
            pass
        # Windows: 둥근 모서리 밖을 투명하게 (실패해도 그냥 사각 카드로 보임)
        if os.name == "nt":
            key = self.pal.get("transparent_key")
            if key:
                try:
                    self.win.attributes("-transparentcolor", key)
                    self.win.configure(bg=key)
                    self._transparent = True
                except Exception:
                    self._transparent = False
        if not self._transparent:
            try:
                self.win.configure(bg=self.pal["bg"])
            except Exception:
                pass
        try:
            self.canvas = tk.Canvas(
                self.win, width=self.w, height=self.h,
                bg=self.pal["transparent_key"] if self._transparent else self.pal["bg"],
                highlightthickness=0, bd=0, cursor="hand2",
            )
            self.canvas.pack(fill="both", expand=True)
            self.canvas.bind("<ButtonPress-1>", self._on_press)
            self.canvas.bind("<B1-Motion>", self._on_motion)
            self.canvas.bind("<ButtonRelease-1>", self._on_release)
            self.canvas.bind("<Double-Button-1>", self._on_double)
        except Exception:
            self.canvas = None
        self._draw()

    # ----- 보이기 / 숨기기 -----
    def is_alive(self) -> bool:
        """위젯 창(Toplevel)이 실제로 살아 있는지 — 파괴됐으면 False (v2.4.2)."""
        win = getattr(self, "win", None)
        if win is None:
            return False
        try:
            return bool(win.winfo_exists())
        except Exception:
            return False

    def show(self, x=None, y=None) -> bool:
        """위젯을 띄운다. v2.4.2: 실제로 떴으면 True, 창이 죽어 있으면 False."""
        if self.win is None or not self.is_alive():
            self._visible = False
            return False
        if x is not None and y is not None:
            self.move_to(x, y)
        else:
            self.move_to(self._x, self._y)
        self._visible = True
        try:
            self.win.deiconify()
            self.win.lift()
            self.win.attributes("-topmost", True)
        except Exception:
            pass
        self._draw()
        self._start_blink()
        return self.is_alive()

    def hide(self):
        self._stop_blink()
        self._visible = False
        if self.win is not None:
            try:
                self.win.withdraw()
            except Exception:
                pass

    def is_visible(self) -> bool:
        return bool(self._visible)

    # ----- 데이터 갱신 -----
    def update_state(self, status=None, count=None, app_counts=None, locked=None):
        if status is not None:
            status = status if status in WIDGET_STATUS_TEXT else "paused"
            if status != self.status:
                self.status = status
                if status == "paused":
                    self._stop_blink()
        if count is not None:
            try:
                self.count = max(0, int(count))
            except (TypeError, ValueError):
                pass
        if app_counts is not None:
            try:
                self.app_counts = {key: max(0, int(app_counts.get(key, 0) or 0))
                                   for key, _label in APP_DEFS}
            except Exception:
                pass
        if locked is not None:
            self.locked = bool(locked)
        self._draw()
        if self._visible and self.status != "paused":
            self._start_blink()

    # ----- 위치 -----
    def move_to(self, x, y) -> tuple:
        if callable(self._screen_size_fn):
            try:
                sw, sh = self._screen_size_fn()
            except Exception:
                sw, sh = 1920, 1080
        else:
            sw, sh = 1920, 1080
        nx, ny = clamp_widget_pos(x, y, self.w, self.h, sw, sh)
        self._x, self._y = nx, ny
        if self.win is not None:
            try:
                self.win.geometry(f"{self.w}x{self.h}+{nx}+{ny}")
            except Exception:
                pass
        return nx, ny

    def screen_rect(self, pad: int = 0):
        """지금 화면에 보이는 위젯 사각형 (x, y, w, h) — 화면 캡처 제외용. 숨김 상태면 None."""
        if not self._visible:
            return None
        x, y, w, h = self._x, self._y, self.w, self.h
        if self.win is not None:
            try:
                wx = int(self.win.winfo_rootx())
                wy = int(self.win.winfo_rooty())
                ww = int(self.win.winfo_width())
                wh = int(self.win.winfo_height())
                if ww > 1 and wh > 1:
                    x, y, w, h = wx, wy, ww, wh
            except Exception:
                pass
        return (int(x) - pad, int(y) - pad, int(w) + 2 * pad, int(h) + 2 * pad)

    # ----- 점멸 (700ms) -----
    def _state_color(self, dim: bool = False) -> str:
        _text, key = WIDGET_STATUS_TEXT.get(self.status, WIDGET_STATUS_TEXT["paused"])
        color = self.pal.get(key, self.pal["grey"])
        return _dim_color(color) if dim else color

    def _dot_color(self, dim=None) -> str:
        if dim is None:
            dim = not self._blink_on
        if self.status == "paused":
            dim = False
        return self._state_color(dim=bool(dim))

    def _start_blink(self):
        if self._blink_job is not None or not self._visible or self.status == "paused":
            return
        if self.win is None:
            return
        try:
            self._blink_job = self.win.after(WIDGET_BLINK_MS, self._blink_tick)
        except Exception:
            self._blink_job = None

    def _stop_blink(self):
        job = self._blink_job
        self._blink_job = None
        self._blink_on = True
        if job is not None and self.win is not None:
            try:
                self.win.after_cancel(job)
            except Exception:
                pass

    def _blink_tick(self):
        self._blink_job = None
        if not self._visible or self.status == "paused":
            self._blink_on = True
            self._apply_dot_color()
            return
        self._blink_on = not self._blink_on
        self._apply_dot_color()
        self._start_blink()

    def _apply_dot_color(self):
        self._dot_fill_color = self._dot_color()
        canvas = self.canvas
        if canvas is not None and self._dot_id is not None:
            try:
                canvas.itemconfigure(self._dot_id, fill=self._dot_fill_color)
            except Exception:
                pass

    # ----- 그리기 -----
    def _draw(self):
        canvas = self.canvas
        if canvas is None:
            return
        pal = self.pal
        w, h = self.w, self.h
        k = w / float(WIDGET_W)
        try:
            canvas.delete("all")
        except Exception:
            return
        # 카드 바탕 (둥근 모서리)
        try:
            if self._transparent:
                canvas.create_polygon(_rounded_points(0, 0, w, h, 10 * k), smooth=True,
                                      splinesteps=12, fill=pal["bg"], outline=pal["border"],
                                      width=1)
            else:
                canvas.create_rectangle(0, 0, w, h, fill=pal["bg"], outline=pal["border"], width=1)
        except Exception:
            pass
        # 맨 위: 상태등 + 상태 글자 (+ 잠금 표시)
        cx, cy, dr = 13 * k, 15 * k, 4.2 * k
        self._dot_fill_color = self._dot_color()
        try:
            self._dot_id = canvas.create_oval(cx - dr, cy - dr, cx + dr, cy + dr,
                                              fill=self._dot_fill_color, outline="")
        except Exception:
            self._dot_id = None
        text, key = WIDGET_STATUS_TEXT.get(self.status, WIDGET_STATUS_TEXT["paused"])
        try:
            canvas.create_text(22 * k, cy, text=text, anchor="w", fill=pal.get(key, pal["grey"]),
                               font=(self._font_family, max(7, int(round(8 * k))), "bold"))
        except Exception:
            pass
        if self.locked:
            try:
                canvas.create_text(w - 8 * k, cy, text="잠금", anchor="e", fill=pal["amber"],
                                   font=(self._font_family, max(6, int(round(7 * k))), "bold"))
            except Exception:
                pass
        # 가운데: 오늘 N건
        try:
            canvas.create_text(w / 2.0, 37 * k, text=f"오늘 {int(self.count)}건", anchor="center",
                               fill=pal["text"],
                               font=(self._font_family, max(8, int(round(12 * k))), "bold"))
        except Exception:
            pass
        # 맨 아래: 배0 쿠0 요0 땡0
        parts = []
        for app_key, label in APP_DEFS:
            short = WIDGET_APP_SHORT.get(app_key, str(label)[:1])
            parts.append(f"{short}{int(self.app_counts.get(app_key, 0) or 0)}")
        try:
            canvas.create_text(w / 2.0, 59 * k, text=" ".join(parts), anchor="center",
                               fill=pal["dim"],
                               font=(self._font_family, max(6, int(round(7 * k)))))
        except Exception:
            pass

    # ----- 드래그 / 클릭 -----
    @staticmethod
    def _event_root_xy(event):
        rx = getattr(event, "x_root", None)
        ry = getattr(event, "y_root", None)
        if rx is None:
            rx = getattr(event, "x", 0)
        if ry is None:
            ry = getattr(event, "y", 0)
        try:
            return int(rx), int(ry)
        except (TypeError, ValueError):
            return 0, 0

    def _on_press(self, event):
        self._dragging = True
        self._drag_moved = False
        self._press_time = time.time()
        self._drag_start = self._event_root_xy(event)
        self._drag_origin = (self._x, self._y)

    def _on_motion(self, event):
        if not self._dragging or self._drag_start is None or self._drag_origin is None:
            return
        rx, ry = self._event_root_xy(event)
        dx = rx - self._drag_start[0]
        dy = ry - self._drag_start[1]
        if max(abs(dx), abs(dy)) > WIDGET_CLICK_TOLERANCE_PX:
            self._drag_moved = True
        if self._drag_moved:
            self.move_to(self._drag_origin[0] + dx, self._drag_origin[1] + dy)

    def _on_release(self, event):
        if not self._dragging:
            return
        self._dragging = False
        if self._drag_moved:
            self._drag_moved = False
            if callable(self._on_move):
                try:
                    self._on_move(self._x, self._y)
                except Exception:
                    pass
            return
        # 드래그가 아닌 짧은 클릭 → 메인 창 복원
        if (time.time() - self._press_time) <= WIDGET_CLICK_MAX_SEC:
            self._click()

    def _on_double(self, event):
        self._dragging = False
        self._drag_moved = False
        self._click()

    def _click(self):
        if callable(self._on_click):
            try:
                self._on_click()
            except Exception:
                pass

    def destroy(self):
        self._stop_blink()
        self._visible = False
        if self.win is not None:
            try:
                self.win.destroy()
            except Exception:
                pass
            self.win = None
        self.canvas = None


# --------------------------------------------------------------------------
# 8-2) v2.5.4: [?] 버튼 사진 캡처 안내 창 (별도 Toplevel · 드래그 · 휠 스크롤)
# --------------------------------------------------------------------------
CAPTURE_GUIDE_FILE = "capture-guide.png"
CAPTURE_GUIDE_TITLE = "버튼 사진 캡처 안내"
#: 100% 기준 안내 창 크기 — UI 배율만큼 커지며 화면 안으로 제한한다
CAPTURE_GUIDE_WIDTH = 560
CAPTURE_GUIDE_HEIGHT = 760
#: 그림을 못 찾거나 Pillow 가 없을 때 보여 주는 3줄 안내 문구
CAPTURE_GUIDE_FALLBACK_LINES = (
    "1. 주문 팝업에서 [수락] 버튼의 글씨와 색깔 부분만 잘 보이게 준비하세요.",
    "2. [설정 열기] → 배달앱 감시 → [버튼 사진 추가/변경]을 누르고, 버튼 안쪽만 드래그하세요.",
    "3. 흰 배경·메뉴 이름·금액은 넣지 말고 버튼 테두리 안쪽만 찍어 저장하세요. (취소 Esc · 닫기 q)",
)


def capture_guide_size(scale: float = 1.0, screen_w: int = 1920, screen_h: int = 1080):
    """안내 창 크기 (가로, 세로) — UI 배율에 맞추고 화면 밖으로 넘치지 않게 한다."""
    try:
        scale = max(1.0, float(scale))
    except (TypeError, ValueError):
        scale = 1.0
    try:
        sw = max(200, int(screen_w))
        sh = max(200, int(screen_h))
    except (TypeError, ValueError):
        sw, sh = 1920, 1080
    w = int(round(CAPTURE_GUIDE_WIDTH * scale))
    h = int(round(CAPTURE_GUIDE_HEIGHT * scale))
    w = max(320, min(w, sw - 80))
    h = max(360, min(h, sh - 100))
    return w, h


def place_capture_guide(master_x: int, master_y: int, master_w: int, master_h: int,
                        win_w: int, win_h: int, screen_w: int = 1920, screen_h: int = 1080):
    """메인 창 바로 옆(오른쪽 → 자리 없으면 왼쪽)에 안내 창을 둠 — 화면 안으로 클램프."""
    try:
        gap = 12
        x = int(master_x) + int(master_w) + gap
        if x + int(win_w) > int(screen_w) - 8:
            x = int(master_x) - int(win_w) - gap
        x = max(8, min(x, int(screen_w) - int(win_w) - 8))
        y = max(8, min(int(master_y), int(screen_h) - int(win_h) - 8))
        return int(x), int(y)
    except (TypeError, ValueError):
        return 8, 8


def prepare_capture_guide_image(image_path, display_width: int, pil_image_cls=None):
    """Pillow 로 capture-guide.png 를 창 폭에 맞게 선명하게(랜초스) 줄인다.

    반환: PIL.Image (실패하면 None). 파일이 없거나 Pillow 가 없어도 예외를 밖으로 내지 않는다.
    """
    try:
        path = Path(image_path)
        if not path.is_file():
            return None
        if pil_image_cls is None:
            from PIL import Image as pil_image_cls
        target_w = max(1, int(display_width))
        with pil_image_cls.open(str(path)) as im:
            w, h = im.size
            if w <= 0 or h <= 0:
                return None
            if target_w >= w:
                return im.copy()
            target_h = max(1, int(round(h * target_w / w)))
            resampling = getattr(pil_image_cls, "Resampling", pil_image_cls)
            filter_ = getattr(resampling, "LANCZOS", 1)
            return im.resize((target_w, target_h), filter_)
    except Exception:
        return None


def make_guide_photo(pil_image):
    """PIL.Image → tkinter 사진 객체 (ImageTk.PhotoImage). 실패하면 None."""
    try:
        from PIL import ImageTk
        return ImageTk.PhotoImage(pil_image)
    except Exception:
        return None


class CaptureGuideWindow:
    """v2.5.4 — [?] 로 여는 별도 캡처 안내 창.

    · 메인 창과 독립적으로 제목줄을 끌어 옮길 수 있고, 마우스 휠로 내용을 스크롤한다.
    · [버튼 사진 추가/변경] 을 눌러도 이 창은 닫히지 않는다(별도 Toplevel · grab 없음).
    · 이미 열려 있으면 MiniApp.open_capture_guide() 가 새로 만들지 않고 bring_to_front().
    · assets\\capture-guide.png 를 창 폭에 맞게 Pillow 로 줄여 보여 주고,
      그림이 없거나 Pillow 가 없으면 3줄 안내 문구로 대신한다.
    """

    def __init__(self, master, pal, image_path=None, font_family="TkDefaultFont", scale: float = 1.0,
                 on_close=None, photo_factory=None, screen_size_fn=None):
        self.master = master
        self.pal = dict(pal or PALETTES["dark"])
        self.image_path = Path(image_path) if image_path else None
        self._font_family = font_family or "TkDefaultFont"
        try:
            self._scale = max(1.0, float(scale))
        except (TypeError, ValueError):
            self._scale = 1.0
        self._on_close = on_close
        self._photo_factory = photo_factory or make_guide_photo
        self._drag_offset = None
        self._closed = False
        self.win = None
        self.canvas = None
        self.inner = None
        self.close_btn = None
        self.header = None
        self.title_lbl = None
        self.image_label = None
        self.fallback_labels = []
        self._img_photo = None
        self.image_loaded = False
        self.image_size = None

        if tk is None:
            return
        sw, sh = 1920, 1080
        try:
            if screen_size_fn is not None:
                sw, sh = screen_size_fn()
            else:
                sw = int(master.winfo_screenwidth())
                sh = int(master.winfo_screenheight())
        except Exception:
            sw, sh = 1920, 1080
        self.win_w, self.win_h = capture_guide_size(self._scale, sw, sh)
        #: 그림을 리사이즈할 폭 (안내 창 폭 - 좌우 여백)
        self.content_width = max(240, self.win_w - self._px(28))

        try:
            self.win = tk.Toplevel(master)
        except Exception:
            self.win = None
            return
        try:
            self.win.title(CAPTURE_GUIDE_TITLE)
        except Exception:
            pass
        try:
            self.win.configure(bg=self.pal["window"])
        except Exception:
            pass
        try:
            self.win.protocol("WM_DELETE_WINDOW", self.close)
        except Exception:
            pass

        self._build()
        self._place(sw, sh)
        try:
            self.win.deiconify()
        except Exception:
            pass
        self.bring_to_front()

    # ----- 작은 도우미 -----
    def _px(self, value) -> int:
        return max(1, int(round(value * self._scale)))

    def _font(self, size: int, weight: str = "normal"):
        return (self._font_family, self._px(size), weight)

    # ----- 내용 만들기 -----
    def _build(self) -> None:
        pal = self.pal
        win = self.win
        # 머리글 — 제목 + 닫기 버튼 (여기를 끌어 창을 옮긴다)
        self.header = tk.Frame(win, bg=pal["card"])
        self.header.pack(fill="x")
        self.title_lbl = tk.Label(
            self.header, text=CAPTURE_GUIDE_TITLE, bg=pal["card"], fg=pal["text"],
            font=self._font(10, "bold"), anchor="w",
        )
        self.title_lbl.pack(side="left", padx=(self._px(10), self._px(6)), pady=self._px(8))
        self.close_btn = tk.Button(
            self.header, text="✕ 닫기", command=self.close, font=self._font(9),
            bg=pal["secondary"], fg=pal["text"], activebackground=pal["secondary_hover"],
            activeforeground=pal["text"], relief="flat", bd=0, highlightthickness=0,
            cursor="hand2", takefocus=0, padx=self._px(8), pady=self._px(3),
        )
        self.close_btn.pack(side="right", padx=(0, self._px(8)), pady=self._px(5))
        for widget in (self.header, self.title_lbl):
            try:
                widget.bind("<ButtonPress-1>", self._begin_drag)
                widget.bind("<B1-Motion>", self._on_drag)
            except Exception:
                pass

        # 본문 — 스크롤 가능한 Canvas + Scrollbar
        body = tk.Frame(win, bg=pal["window"])
        body.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(body, bg=pal["window"], highlightthickness=0, bd=0)
        try:
            self.vbar = tk.Scrollbar(body, orient="vertical", command=self.canvas.yview,
                                    width=self._px(10), bg=pal["scroll_thumb"],
                                    troughcolor=pal["scroll_trough"],
                                    activebackground=pal["scroll_active"],
                                    highlightthickness=0, bd=0, relief="flat")
            self.vbar.pack(side="right", fill="y")
        except Exception:
            self.vbar = None
        self.canvas.pack(side="left", fill="both", expand=True)
        try:
            self.canvas.configure(yscrollcommand=(self.vbar.set if self.vbar is not None else None))
        except Exception:
            pass
        self.inner = tk.Frame(self.canvas, bg=pal["window"])
        self._inner_id = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        try:
            self.inner.bind("<Configure>", self._on_inner_configure)
            self.canvas.bind("<Configure>", self._on_canvas_configure)
        except Exception:
            pass
        # 마우스 휠 — 이 창 위에서는 이 창만 스크롤하고 메인 창에는 넘기지 않는다
        for seq in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            try:
                self.win.bind(seq, self._on_mousewheel)
            except Exception:
                pass

        # 그림 — Pillow 로 창 폭에 맞게 리사이즈. 실패하면 3줄 안내 문구.
        resized = prepare_capture_guide_image(self.image_path, self.content_width) \
            if self.image_path is not None else None
        photo = None
        if resized is not None:
            try:
                photo = self._photo_factory(resized)
            except Exception:
                photo = None
        if photo is not None:
            self.image_loaded = True
            self.image_size = tuple(getattr(resized, "size", (self.content_width, 0)))
            self._img_photo = photo  # 가비지 컬렉션 방지
            self.image_label = tk.Label(self.inner, image=photo, bg=pal["window"], bd=0)
            self.image_label.pack(anchor="n", pady=(0, self._px(6)))
        else:
            self._build_fallback()

    def _build_fallback(self) -> None:
        """그림을 못 찾거나 Pillow 가 없을 때의 안전한 3줄 안내 문구."""
        pal = self.pal
        wrap = max(self._px(140), self.content_width - self._px(24))
        for line in CAPTURE_GUIDE_FALLBACK_LINES:
            lbl = tk.Label(
                self.inner, text=line, bg=pal["window"], fg=pal["text"],
                font=self._font(9), justify="left", anchor="w", wraplength=wrap,
            )
            lbl.pack(fill="x", anchor="w", padx=self._px(12), pady=self._px(6))
            self.fallback_labels.append(lbl)

    # ----- 위치 · 크기 -----
    def _place(self, sw: int, sh: int) -> None:
        try:
            mx = int(self.master.winfo_rootx())
            my = int(self.master.winfo_rooty())
            mw = int(self.master.winfo_width())
        except Exception:
            mx, my, mw = 0, 0, 380
        x, y = place_capture_guide(mx, my, mw, 700, self.win_w, self.win_h, sw, sh)
        self._position = (x, y)
        try:
            self.win.geometry(f"{self.win_w}x{self.win_h}+{x}+{y}")
        except Exception:
            pass

    # ----- 스크롤 -----
    def _on_inner_configure(self, _event=None) -> None:
        self._sync_scrollregion()

    def _sync_scrollregion(self) -> None:
        try:
            box = self.canvas.bbox("all")
            if box:
                self.canvas.configure(scrollregion=box)
        except Exception:
            pass

    def _on_canvas_configure(self, event) -> None:
        try:
            width = int(getattr(event, "width", 0) or 0)
            if width > 0:
                self.canvas.itemconfigure(self._inner_id, width=width)
        except Exception:
            pass
        self._sync_scrollregion()

    def _on_mousewheel(self, event):
        try:
            num = getattr(event, "num", None)
            if num == 4:
                delta = -1
            elif num == 5:
                delta = 1
            else:
                delta = -1 if getattr(event, "delta", 0) > 0 else 1
            self.canvas.yview_scroll(delta, "units")
        except Exception:
            pass
        return "break"

    # ----- 끌어서 창 옮기기 -----
    def _begin_drag(self, event):
        try:
            self._drag_offset = (
                int(event.x_root) - int(self.win.winfo_rootx()),
                int(event.y_root) - int(self.win.winfo_rooty()),
            )
        except Exception:
            self._drag_offset = None
        return "break"

    def _on_drag(self, event):
        if self._drag_offset is None:
            return "break"
        try:
            x = int(event.x_root) - self._drag_offset[0]
            y = int(event.y_root) - self._drag_offset[1]
            self._position = (x, y)
            self.win.geometry(f"+{x}+{y}")
        except Exception:
            pass
        return "break"

    # ----- 상태 · 닫기 -----
    def is_alive(self) -> bool:
        if self._closed or self.win is None:
            return False
        try:
            return bool(self.win.winfo_exists())
        except Exception:
            return False

    def bring_to_front(self) -> None:
        if not self.is_alive():
            return
        try:
            self.win.deiconify()
        except Exception:
            pass
        try:
            self.win.lift()
        except Exception:
            pass
        try:
            self.win.focus_force()
        except Exception:
            pass

    def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        win = self.win
        self.win = None
        if win is not None:
            try:
                win.destroy()
            except Exception:
                pass
        cb = self._on_close
        self._on_close = None
        if callable(cb):
            try:
                cb()
            except Exception:
                pass


# --------------------------------------------------------------------------
# 9) 미니 창 본체
# --------------------------------------------------------------------------
COMMON_SLIDERS = [
    # (config 키, 표시 이름, 범위, 단위, 팔레트 색 키, 쉬운 한 줄 설명 — v2.4)
    ("initial_click_delay_sec", "초기 클릭 대기", DELAY_RANGE, "초", "amber",
     "버튼 보인 뒤 잠깐 기다렸다가 재확인 (오클릭 방지)"),
    ("scan_interval_sec", "감시 주기", SCAN_RANGE, "초", "amber",
     "몇 초마다 화면을 확인할지 (짧을수록 빠름)"),
    ("cooldown_sec", "쿨타임", COOLDOWN_RANGE, "초", "amber",
     "한 번 누른 뒤 같은 버튼 쉬는 시간 (중복 클릭 방지)"),
]


class MiniApp:
    """미니 창 본체. tkinter 위젯은 run_gui() 에서 준비한 module 전역(tk 등)을 사용한다."""

    def __init__(self, root, core, base_dir: Path | None = None, python_exe: str | None = None,
                 paths: AppPaths | None = None):
        self.root = root
        self.core = core
        # v2.5.0: Program Files/PyInstaller 설치본이면 사용자 데이터를 %APPDATA%\주문자동수락에
        if paths is None:
            paths = resolve_paths(app_dir=base_dir) if base_dir is not None else resolve_paths()
        self.paths = paths
        try:
            self.data_prepare_report = prepare_data_dir(paths)
        except Exception:
            self.data_prepare_report = {"created_dir": False, "copied": []}
        self.app_dir = paths.app_dir
        self.resource_dir = paths.resource_dir
        self.base_dir = paths.data_dir
        self.config_path = self.base_dir / "config.json"
        self.state_path = self.base_dir / "gui_state.json"
        self.templates_dir = self.base_dir / "templates"
        self.log_path = self.base_dir / "logs" / "auto_accept.log"
        self.icon_png = paths.find_resource("assets", "order_auto_accept.png")
        self.icon_ico = paths.find_resource("assets", "order_auto_accept.ico")
        self.python_exe = python_exe or sys.executable
        self.ps_runner = None  # None → 실제 PowerShell

        self.font_family = _pick_font_family(tkfont, root)
        self.mono_family = _pick_mono_family(tkfont, root)
        self.emoji_family = _pick_emoji_family(tkfont, root)

        prefs = get_gui_prefs(self.state_path)
        self.theme = prefs["theme"]  # 저장값이 없으면 항상 "dark"
        self.pal = PALETTES[self.theme]
        self.always_on_top = prefs["always_on_top"]
        self.saved_window = prefs["window"]          # v2.1: 마지막 창 위치·크기
        self.saved_geometry = prefs["geometry"]      # v2 호환(문자열)
        self.ui_scale_pct = prefs["ui_scale_pct"]    # 100/125/150/175/200
        # v2.4.1: 사용자가 골라 둔 최근 기록 줄 수 단계(1·4·8·12·16·20 · 기본 4)
        # (호환용 이름 self.log_visible_lines 는 이 값을 읽고 쓰는 property)
        self.preferred_log_lines = snap_log_visible_lines(prefs["log_visible_lines"])
        # v2.4.1: 마지막으로 누른 프리셋 기억 (슬라이더를 직접 움직이면 None 으로 해제)
        self.last_preset = prefs.get("last_preset")
        self._preset_manual = bool(prefs.get("preset_manual", False))
        self.settings_open = prefs["settings_open"]  # 기본: 접힘
        self.auto_lock_on_run = prefs["auto_lock_on_run"]  # 감시 시작 시 자동 화면 잠금 (기본 ON)
        self.minimize_to_widget = prefs["minimize_to_widget"]  # 최소화하면 미니 위젯으로 (v2.2, 기본 ON)
        self.start_in_widget_mode = prefs["start_in_widget_mode"]  # v2.5.4: 항상 False 고정 (일반 창으로 시작)
        self.saved_widget_pos = prefs["widget"]                # 위젯 마지막 위치 (widget_x, widget_y)
        self.ui_locked = False        # 화면 잠금 상태 (오조작 방지)
        self._lock_auto = False       # 지금 잠금이 자동 활성화된 것인지 (수동 잠금과 구분)
        self.widget_mode = False      # 메인 창을 숨기고 위젯만 보이는 상태 (v2.2)
        self.widget = None            # FloatingWidget — 필요할 때 만든다
        self.guide_win = None         # v2.5.4: [?] 캡처 안내 창 (CaptureGuideWindow)
        self._widget_icon_photo = None  # 위젯 Toplevel 아이콘 참조 (GC 방지)
        self._icon_photo = None         # 메인 창 아이콘 참조 (GC 방지)
        self._unmap_guard = False       # withdraw 중 <Unmap> 무시용

        self.counter = DailyCounter(self.state_path)
        self.app_counts = DailyAppCounts(self.state_path)  # v2.2: 앱별 오늘 건수
        self.dry_run = True
        self.restore_mouse = True
        self.enabled = {key: True for key, _ in APP_DEFS}
        self.counts = template_counts(self.templates_dir)
        self.common_settings = dict(DEFAULT_COMMON)
        self.app_conf = {key: float(DEFAULT_COMMON["confidence"]) for key, _ in APP_DEFS}
        self.shortcut_supported = shortcut_supported()
        self.shortcut_state = {"desktop": False, "startup": False}

        self.log_lines = deque(maxlen=LOG_KEEP_LINES)
        # v2.3: 화면(최근 기록)에 보이지 않는 UI 조작 기록은 여기에만 조용히 쌓아 둔다
        # (디버깅·테스트용. 화면에는 절대 표시되지 않는다)
        self.hidden_log_lines = deque(maxlen=200)
        self.ui_queue = queue.Queue()
        self.running = False
        self.capture_proc = None
        self.capture_auto_paused = False
        self._quitting = False
        self._hotkeys_ok = False
        self._window_icon = None
        self._header_icon = None
        self.lock_btn = None
        self.lock_status_lbl = None
        self._slider_widgets = {}
        self._scroll_pos = 0.0
        self._following_log = True       # 새 기록이 오면 맨 아래로 따라가기
        self._geometry_job = None        # 창 위치 저장 예약
        self._pending_geometry = None    # <Configure> 로 받은 마지막 창 좌표
        self._update_busy = False        # 업데이트 확인·내려받기 중복 방지
        self.update_status_text = ""     # v2.3.2: 헤더 업데이트 상태 문구
        # v2.4: 러닝타임 누적 — 실전 모드 + 감시 중일 때만 흐른다
        self._run_elapsed_accum = 0.0    # 지금까지 흐른(누적) 시간(초)
        self._run_started_at = None      # 지금 흐르고 있다면 그 시작 시각 (time.monotonic)
        self._runtime_job = None         # v2.3.2: 러닝타임 갱신 예약
        self._auto_check_job = None      # v2.3.2: 실행 직후 자동 업데이트 확인 예약
        # v2.5.0: 원격 스위치 · 공지 (status.json) — 실패해도 앱을 막지 않는다
        self._auto_status_job = None     # 실행 직후 status.json 확인 예약
        self._status_busy = False        # 확인 중복 방지
        self.remote_blocked = False      # enabled=false 로 원격 종료된 상태
        self.remote_notice_shown = False # 공지/종료 안내를 이미 보여 줬는지 (실행 중 1회)
        self.contact_note = ""           # status.json 의 contact_note
        self.last_remote_status = None   # 마지막으로 받은 status 결과
        # v2.4: 5분 미사용 자동 잠금
        self._last_human_activity_at = time.monotonic()
        self._last_idle_check_at = 0.0
        self.preset_buttons = {}         # v2.4: 원터치 프리셋 3존 버튼
        self._shown_log_lines = None     # v2.4.1: 지금 Text 위젯에 보이는 줄 수 (클램프 추적)
        self._pending_ui_scale = self.ui_scale_pct
        self._cards_need_h = 0
        self._log_line_h = 16
        self.updater = load_updater(self.resource_dir)
        if self.updater is None and self.resource_dir != self.base_dir:
            self.updater = load_updater(self.base_dir)

        self.engine = WatchEngine(
            core,
            config_path=self.config_path,
            templates_dir=self.templates_dir,
            log_path=self.log_path,
            on_event=self._on_engine_event,
            counter=self.counter,
        )

        # ---- 창 기본 설정 ----
        self.scale = self._detect_scale()
        self.base_w = int(round(BASE_WINDOW_W * self.scale * self.ui_factor))
        self.base_h = int(round(BASE_WINDOW_H * self.scale * self.ui_factor))
        root.title(WINDOW_TITLE)
        root.configure(bg=self.pal["window"])
        # v2.3.1: 마우스로 창을 늘리고 줄이지 않는다 — 크기는 배율·설정 열기/접기·
        # 최근 기록 ▲/▼ 로만 정확히 바뀐다 (resizable(False, False))
        root.resizable(False, False)
        self._apply_window_geometry()
        self._apply_topmost()
        self._apply_window_icon()

        # ---- 설정 읽기 / UI 구성 ----
        ok = self.engine.reload()
        self._sync_from_engine()
        self._load_config_values()
        self._build_ui()
        # v2.3.1: 실제 배치된 고정 상단 높이를 잰 뒤 목표 크기로 딱 맞춘다 (x, y 유지)
        self._apply_target_window_size()
        # v2.4.1: 저장해 둔 줄 수 단계가 지금 화면에 안 들어가면(예: 200% 상태 저장) 닿는 단계로 클램프
        try:
            self._clamp_preferred_log_lines()
        except Exception:
            pass
        self._update_log_line_controls()
        self._render_logs()
        self._update_badge()
        self._update_main_button()
        self._update_count()
        self._apply_panel_heights()

        self.root.protocol("WM_DELETE_WINDOW", self.request_quit)
        try:
            self.root.bind("<Configure>", self._on_root_configure)
            self.root.bind("<Unmap>", self._on_root_unmap)
        except Exception:
            pass
        self._register_hotkeys()

        # ---- 감시 시작 (기존 3_실행.bat 처럼 창을 열면 바로 시작) ----
        self.engine.start()
        self.set_running(True, announce=False)
        total = sum(self.counts.values())
        if total:
            self.add_log("info", f"감시 시작 · 사진 {total}장")
        else:
            self.add_log("info", "사진 없음 — 버튼 사진을 먼저 추가하세요")
        if not ok:
            self._show_message("config.json 오류", self.engine.last_error or "config.json 을 읽지 못했습니다.")
        self._update_window_rect()
        self._refresh_shortcut_state()
        # v2.4~v2.5.3: '시작 시 바로 위젯(최소화) 모드로' 옵션이 켜져 있으면 위젯만 띄웠다.
        # v2.5.4: 이 옵션은 없앴고 start_in_widget_mode 는 항상 False 라 일반 창으로 시작한다.
        if self.start_in_widget_mode:
            try:
                self.enter_widget_mode(announce=False)
            except Exception:
                pass
        self.root.after(120, self._poll)
        # v2.3.2: 러닝타임 15초마다 갱신 + 실행 1.5초 뒤 조용히 업데이트 1회 확인
        try:
            self._runtime_job = self.root.after(RUNTIME_TICK_MS, self._runtime_tick)
        except Exception:
            self._runtime_job = None
        try:
            self._auto_check_job = self.root.after(AUTO_UPDATE_CHECK_MS, self._auto_check_update)
        except Exception:
            self._auto_check_job = None
        # v2.5.0: 실행 1.5초 뒤 백그라운드 스레드로 원격 status.json 을 조용히 1회 확인
        try:
            self._auto_status_job = self.root.after(STATUS_CHECK_DELAY_MS, self._auto_check_status)
        except Exception:
            self._auto_status_job = None

    # ----- UI 배율 도우미 -----
    @property
    def ui_factor(self) -> float:
        """UI 배율(100~200%) → 곱하는 값."""
        return ui_scale_factor(self.ui_scale_pct)

    # v2.4.1: 호환용 이름 — 예전 코드·테스트가 쓰는 log_visible_lines 는
    # "사용자가 골라 둔 줄 수 단계"(preferred_log_lines)를 그대로 가리킨다.
    @property
    def log_visible_lines(self) -> int:
        return snap_log_visible_lines(getattr(self, "preferred_log_lines", DEFAULT_LOG_LINES))

    @log_visible_lines.setter
    def log_visible_lines(self, value) -> None:
        self.preferred_log_lines = snap_log_visible_lines(value)

    def px(self, value) -> int:
        """여백·버튼 높이 등 픽셀 값을 배율에 맞춰 키운다."""
        return scaled(value, self.ui_factor)

    def fs(self, size, minimum: int = 6) -> int:
        """글꼴 크기를 배율에 맞춰 키운다."""
        return max(minimum, scaled(size, self.ui_factor))

    def _f(self, size, style=None):
        """(글꼴, 크기) 또는 (글꼴, 크기, 굵기) 튜플 — UI 배율 적용."""
        if style:
            return (self.font_family, self.fs(size), style)
        return (self.font_family, self.fs(size))

    def _mf(self, size):
        """고정폭(기록용) 글꼴."""
        return (self.mono_family, self.fs(size))

    def _log_font(self):
        """최근 기록 글꼴 (v2.3) — UI 배율에 따라 확실히 커진다 (100% 8pt … 200% 18pt)."""
        getattr_scale = getattr(self, "_log_font_size", None)
        size = int(getattr_scale) if getattr_scale else log_font_size_for(self.ui_scale_pct)
        return (self.mono_family, max(8, size))

    # ----- 창 크기/위치 -----
    def _detect_scale(self) -> float:
        try:
            dpi = float(self.root.winfo_fpixels("1i"))
        except Exception:
            return 1.0
        if dpi <= 0:
            return 1.0
        return max(1.0, min(2.0, round(dpi / 96.0, 2)))

    def _screen_size(self) -> tuple:
        try:
            screen_w = int(self.root.winfo_screenwidth())
            screen_h = int(self.root.winfo_screenheight())
        except Exception:
            screen_w, screen_h = 1920, 1080
        return max(200, screen_w), max(200, screen_h)

    def _apply_window_geometry(self) -> None:
        """저장된 마지막 **위치**에 창을 열고, 크기는 상태(배율·설정·기록 줄 수)로 정한다.

        v2.3.1: 마우스로 크기를 바꾸지 않으므로(resizable False) 크기는 저장하지 않고
        매번 목표 크기(_target_window_size)로 맞춥니다. 위치 (x, y) 만 저장값을 쓰고
        화면 밖 좌표만 화면 안으로 보정합니다.
        """
        root = self.root
        screen_w, screen_h = self._screen_size()
        w, h = self._target_window_size()
        saved = self.saved_window or {}
        if saved and all(k in saved for k in ("x", "y")):
            x, y = int(saved["x"]), int(saved["y"])
        else:
            x = screen_w - w - 24
            y = 24
        h = min(h, self._screen_height_limit(y=y))
        x, y, w, h = clamp_window_rect(x, y, w, h, screen_w, screen_h)
        x, y = fit_window_in_screen(x, y, w, h, screen_w, screen_h)
        self._geometry = (w, h, x, y)
        self._pending_geometry = (w, h, x, y)
        try:
            root.geometry(f"{w}x{h}+{x}+{y}")
        except Exception:
            pass
        try:
            min_w = max(MIN_WINDOW_W, self.px(300))
            min_h = self._min_window_height()
            root.minsize(min_w, min_h)
        except Exception:
            pass

    def _content_size(self):
        """스크롤 내용(설정 inner)의 필요 너비·높이."""
        try:
            return int(self.inner.winfo_reqwidth()), int(self.inner.winfo_reqheight())
        except Exception:
            return self.base_w, self.base_h

    def _fixed_top_height(self) -> int:
        """고정 영역(헤더 · [위젯][잠금] · 상태 카드 · 설정 열기/접기)이 차지하는 높이.

        v2.3.1: 이 영역은 스크롤하지 않고 항상 맨 위에 고정됩니다. 실제 배치된 높이
        (winfo_reqheight)를 재고, 화면 없이 도는 테스트처럼 값이 비현실적이면 배율에
        맞춘 어림값을 씁니다.
        """
        try:
            self.root.update_idletasks()
        except Exception:
            pass
        try:
            measured = int(self.top_area.winfo_reqheight())
        except Exception:
            measured = 0
        floor_h = self.px(120)
        cap = self.px(320)
        if measured < floor_h or measured > cap:
            measured = self.px(FIXED_TOP_EST_PX)
        return max(floor_h, min(int(measured), cap))

    def _current_window_origin(self) -> tuple:
        """창 프레임 좌상단 (x, y) — geometry("WxH+X+Y") 에 그대로 써도 되는 좌표계.

        v2.3.1 (위치 미끄러짐 버그 수정):
        Windows Tk 의 winfo_rootx()/winfo_rooty() 는 타이틀바·테두리 안쪽(클라이언트 영역)
        좌표라, 그대로 geometry() 의 +x+y 에 넣으면 타이틀바 높이(~31px)만큼 배율을 바꿀 때마다
        창이 아래로 밀려 내려갔다.
          · winfo_x(), winfo_y() 를 먼저 보고,
          · root.geometry() 의 +x+y 도 함께 읽어, 둘이 타이틀바만큼 어긋나면 geometry() 쪽을 쓴다.
          · 어느 쪽도 못 읽으면 지금까지 기억한 self._geometry 의 (x, y).
        타이틀바 높이를 더하거나 빼는 보정은 절대 하지 않는다 (누적 드리프트의 원인).
        """
        gx = gy = None
        try:
            parsed = parse_window_geometry(self.root.geometry())
            if parsed:
                gx, gy = parsed[2], parsed[3]
        except Exception:
            pass
        wx = wy = None
        try:
            wx = int(self.root.winfo_x())
            wy = int(self.root.winfo_y())
        except Exception:
            wx = wy = None
        if wx is not None and wy is not None:
            if gx is None or (abs(wx - gx) <= 4 and abs(wy - gy) <= 4):
                return wx, wy
            return gx, gy
        if gx is not None:
            return gx, gy
        try:
            return int(self._geometry[2]), int(self._geometry[3])
        except Exception:
            return 0, 0

    def _current_window_width(self) -> int:
        """지금 창 폭(px) — 스마트 앵커(왼쪽/오른쪽 기준) 판단용."""
        try:
            parsed = parse_window_geometry(self.root.geometry())
            if parsed and parsed[0] > 1:
                return int(parsed[0])
        except Exception:
            pass
        try:
            w = int(self.root.winfo_width())
            if w > 1:
                return w
        except Exception:
            pass
        try:
            return int(self._geometry[0])
        except Exception:
            return int(getattr(self, "base_w", BASE_WINDOW_W) or BASE_WINDOW_W)

    def _target_window_size(self, scale=None, settings_open=None, log_lines=None) -> tuple:
        """지금 UI 배율·설정 열림·최근 기록 줄 수에 맞는 창 목표 크기 (w, h).

        고정 상단은 실제 배치된 높이(_fixed_top_height)를 쓴다 — 화면이 실제로 띄워진
        뒤에는 그 값이 어림값보다 정확해서, 최근 기록이 딱 고른 줄 수만큼 들어간다.

        v2.4.1: log_lines 를 지정하지 않으면 지금 설정 열림 상태에서 화면에 들어가는
        만큼(_effective_log_lines)을 쓴다. 설정을 열어 창이 화면을 넘칠 때만 잠깐
        클램프되고, 사용자가 골라 둔 단계(preferred_log_lines)는 그대로 남는다.
        """
        sc = self.scale if scale is None else scale
        open_ = self.settings_open if settings_open is None else settings_open
        if log_lines is None:
            lines = self._effective_log_lines(settings_open=open_)
        else:
            lines = snap_log_visible_lines(log_lines)
        w, h = target_window_size(self.ui_scale_pct, sc, open_, lines)
        # v2.5.0: 맨 아래 제작자 표기 푸터가 차지하는 높이를 목표 높이에 더한다
        h += scaled(FOOTER_HEIGHT_PX, self.ui_factor)
        if scale is None:
            try:
                est_fixed = scaled(FIXED_TOP_EST_PX, self.ui_factor)
                measured = self._fixed_top_height()
                if measured and measured != est_fixed:
                    h = max(240, int(h - est_fixed + int(measured)))
            except Exception:
                pass
        return w, h

    def _screen_height_limit(self, y=None) -> int:
        """창이 화면(작업표시줄 여유 포함)을 넘지 않는 최대 높이."""
        _screen_w, screen_h = self._screen_size()
        limit = min(int(screen_h * SCREEN_HEIGHT_FRACTION), int(screen_h - TASKBAR_RESERVE_PX))
        return max(240, int(limit))

    def _max_fit_log_lines(self, pct=None, settings_open=None) -> int:
        """지금 배율·설정 열림 상태·화면 높이에서 창 안에 들어가는 최대 줄 수 (v2.4.1).

        v2.4.1: 배율별 인위적 최대치(1/2줄 상한)를 없앴다. 실제 남은 화면 높이
        (화면 높이 − 작업표시줄 자리 − 현재 헤더/컨트롤(고정 상단) − 최근 기록 카드
        머리글·여백 − 설정이 열려 있으면 열린 설정 영역 높이)를 줄 높이로 나눈 값을
        그대로 쓴다. 절대 상한은 LOG_LINE_STEPS 의 마지막 단계(20줄)뿐이다.

        · 설정이 닫혀 있으면: 200% 라도 화면에 닿는 만큼(예: 1920x1080 에서 8줄)
        · 설정이 열려 있으면: 그 순간 남는 높이만큼 (열기 전에 고른 단계는 건드리지 않음)
        """
        pct = self.ui_scale_pct if pct is None else snap_ui_scale_pct(pct)
        factor = ui_scale_factor(pct)
        open_ = self.settings_open if settings_open is None else settings_open
        fixed_h = scaled(FIXED_TOP_EST_PX, factor)
        if pct == self.ui_scale_pct:
            try:
                measured = self._fixed_top_height()
                if measured:
                    fixed_h = max(fixed_h, int(measured))
            except Exception:
                pass
        line_h = max(1, log_line_height_for(log_font_size_for(pct)))
        # v2.5.0: 맨 아래 제작자 표기 푸터가 차지하는 높이도 빼고 남은 높이를 계산한다
        room = (self._screen_height_limit() - fixed_h - scaled(LOG_CARD_CHROME_PX, factor)
                - scaled(FOOTER_HEIGHT_PX, factor))
        if open_:
            room -= scaled(SETTINGS_AREA_EST_PX, factor)
        if room <= 0:
            return int(MIN_LOG_LINES)
        fit = int(room // line_h)
        return max(MIN_LOG_LINES, min(MAX_LOG_LINES, fit))

    def _effective_log_lines(self, settings_open=None) -> int:
        """지금 실제로 화면에 보여 줄 최근 기록 줄 수 (v2.4.1).

        사용자가 골라 둔 단계(preferred_log_lines)를 지금 설정 열림 상태에서 화면에
        들어가는 만큼(_max_fit_log_lines)으로만 잠깐 클램프한 값. 저장값은 건드리지
        않으므로 설정을 다시 닫으면 원래 고른 단계로 그대로 복원된다.
        """
        open_ = self.settings_open if settings_open is None else settings_open
        preferred = snap_log_visible_lines(getattr(self, "preferred_log_lines", DEFAULT_LOG_LINES))
        try:
            fit = self._max_fit_log_lines(settings_open=open_)
        except Exception:
            fit = MAX_LOG_LINES
        return max(MIN_LOG_LINES, min(preferred, int(fit)))

    def _min_window_height(self) -> int:
        """창 최소 높이 — 지금 골라 둔 줄 수 단계(화면에 들어가는 만큼)가 보이는 높이 (v2.4.1)."""
        factor = self.ui_factor
        line_h = log_line_height_for(log_font_size_for(self.ui_scale_pct))
        preferred = snap_log_visible_lines(getattr(self, "preferred_log_lines", DEFAULT_LOG_LINES))
        try:
            fit_closed = self._max_fit_log_lines(settings_open=False)
        except Exception:
            fit_closed = MAX_LOG_LINES
        lines = max(MIN_LOG_LINES, min(preferred, int(fit_closed)))
        try:
            fixed_h = self._fixed_top_height()
        except Exception:
            fixed_h = scaled(FIXED_TOP_EST_PX, factor)
        base = fixed_h + scaled(LOG_CARD_CHROME_PX, factor) + lines * line_h
        # v2.5.0: 맨 아래 제작자 표기 푸터 높이를 더한다
        base += scaled(FOOTER_HEIGHT_PX, factor)
        return max(240, int(base))

    def _apply_target_window_size(self) -> None:
        """지금 상태(배율 · 설정 열림 · 최근 기록 줄 수)의 목표 크기로 창을 맞춘다 (v2.3.1).

        · 위치 (x, y) 는 geometry() 좌표계 그대로 유지 → 타이틀바 보정 없음(미끄러짐 없음).
        · minsize 를 먼저 새 목표에 맞춰 바꾼 뒤 geometry 를 적용해야, 줄어들 때 예전
          minsize 에 막히지 않는다.
        · 크기는 오직 이 함수(배율·설정 열기/접기·기록 ▲/▼)로만 바뀐다 (resizable False).
        """
        screen_w, screen_h = self._screen_size()
        x, y = self._current_window_origin()
        cur_w = self._current_window_width()
        new_w, new_h = self._target_window_size()
        new_h = min(new_h, self._screen_height_limit(y=y))
        new_w = min(new_w, screen_w)
        # v2.3.2 스마트 앵커: 오른쪽 절반에 둔 창은 오른쪽 끝을 고정한 채 왼쪽으로만 커지고 준다
        x = anchored_window_x(x, cur_w, new_w, screen_w)
        x, y, new_w, new_h = clamp_window_rect(x, y, new_w, new_h, screen_w, screen_h)
        # 새 크기가 화면 오른쪽·작업표시줄 위 아래를 넘칠 때만 안쪽으로 최소한 당긴다
        # (평소엔 (x, y) 그대로 — 위치 미끄러짐 없음)
        x, y = fit_window_in_screen(x, y, new_w, new_h, screen_w, screen_h)
        try:
            self.root.minsize(max(MIN_WINDOW_W, self.px(300)), self._min_window_height())
        except Exception:
            pass
        self._geometry = (new_w, new_h, x, y)
        self._pending_geometry = (new_w, new_h, x, y)
        try:
            self.root.geometry(f"{new_w}x{new_h}+{x}+{y}")
        except Exception:
            pass
        self._apply_panel_heights(new_h)

    def _cards_need_height(self) -> int:
        """고정 상단 + (설정이 펼쳐져 있으면) 설정 스크롤 내용이 필요한 높이."""
        try:
            self.root.update_idletasks()
        except Exception:
            pass
        fixed_h = self._fixed_top_height()
        if not self.settings_open:
            return fixed_h
        _w, need_h = self._content_size()
        if need_h <= 1:
            need_h = int(getattr(self, "_cards_need_h", 0) or self.px(430))
        return fixed_h + max(self.px(60), int(need_h))

    def _apply_panel_heights(self, window_h=None) -> tuple:
        """창 높이를 (고정 상단, 설정 스크롤 영역, 최근 기록)에 배분한다.

        v2.3.1:
          · 고정 상단(헤더 · [위젯][잠금] · 상태 카드 · 설정 열기/접기)은 늘 제 높이를 쓴다.
          · 최근 기록은 선택한 줄 수(preferred_log_lines)만큼 자리를 잡는다 (기본 4줄).
          · 설정이 펼쳐지면 남는 높이는 설정 스크롤 영역이 쓰고, 내용이 길면 그 안에서 스크롤.
          · 설정이 접혀 있으면 설정 영역은 0.

        v2.4.1: 보여 줄 줄 수(wanted)은 사용자가 골라 둔 단계를 _max_fit_log_lines
        (지금 설정 열림 상태의 실제 남은 화면 높이) 안으로만 잠깐 클램프한 값이다.
        높이가 바뀌면 최근 기록을 항상 맨 밑(최신)으로 고정한다.
        """
        if window_h is None:
            try:
                window_h = int(self.root.winfo_height())
            except Exception:
                window_h = self.base_h
        if window_h <= 1:
            window_h = self.base_h
        fixed_h = self._fixed_top_height()
        line_h = max(8, int(getattr(self, "_log_line_h", 0) or
                            log_line_height_for(log_font_size_for(self.ui_scale_pct))))
        chrome_h = self.px(LOG_CARD_CHROME_PX)
        preferred = snap_log_visible_lines(getattr(self, "preferred_log_lines", DEFAULT_LOG_LINES))
        fit_now = self._max_fit_log_lines(settings_open=self.settings_open)
        wanted = max(MIN_LOG_LINES, min(preferred, int(fit_now)))
        log_need_h = chrome_h + wanted * line_h
        footer_h = self.px(FOOTER_HEIGHT_PX)   # v2.5.0: 맨 아래 제작자 표기 푸터
        settings_h = 0
        if self.settings_open:
            settings_h = max(self.px(40), int(window_h - fixed_h - log_need_h - footer_h))
            _w, need_h = self._content_size()
            if need_h > 1:
                self._cards_need_h = int(need_h)
        canvas = getattr(self, "cards_canvas", None)
        if canvas is not None:
            try:
                canvas.configure(height=int(max(1, settings_h)))
            except Exception:
                pass
        avail_log_h = window_h - fixed_h - settings_h - footer_h
        lines = int((avail_log_h - chrome_h) // line_h) if line_h > 0 else MIN_LOG_LINES
        lines = max(MIN_LOG_LINES, min(lines, MAX_LOG_LINES))
        shown = max(MIN_LOG_LINES, int(lines))
        widget = getattr(self, "log_text", None)
        if widget is not None:
            try:
                widget.configure(height=shown)
            except Exception:
                pass
        # v2.4.1: 글상자 높이가 바뀌면 Tk 가 보기를 맨 위로 되돌릴 수 있어서 맨 밑(최신)으로 고정
        if getattr(self, "_shown_log_lines", shown) != shown:
            self._pin_log_to_latest()
        self._shown_log_lines = shown
        self._sync_scrollregion()
        return fixed_h + settings_h, max(0, avail_log_h), lines

    def _fit_window_to_content(self) -> None:
        """(v2.3.1) 창 크기는 늘 목표 크기로 — 내용을 잰 뒤 목표 크기로 맞춘다."""
        self._apply_target_window_size()

    def _ensure_visible_height(self) -> None:
        """(v2.3.1) 설정을 펼치면 목표 크기로 늘리고, 접으면 정확히 원래 크기로 되돌린다."""
        self._apply_target_window_size()

    # ----- 창 이동·크기 변경 → 마지막 위치 저장 -----
    def _on_root_configure(self, event=None) -> None:
        """창을 옮기거나 크기를 바꿀 때마다 위치·크기를 기억하고 높이 배분을 다시 한다."""
        widget = getattr(event, "widget", None)
        if widget is not None and widget is not self.root:
            return
        try:
            w = int(getattr(event, "width", 0) or 0)
            h = int(getattr(event, "height", 0) or 0)
        except (TypeError, ValueError):
            w = h = 0
        if w <= 1:
            try:
                w = int(self.root.winfo_width())
            except Exception:
                w = self.base_w
        if h <= 1:
            try:
                h = int(self.root.winfo_height())
            except Exception:
                h = self.base_h
        try:
            x, y = self._current_window_origin()
        except Exception:
            x, y = self._geometry[2], self._geometry[3]
        self._pending_geometry = (w, h, x, y)
        self._geometry = (w, h, x, y)
        self._apply_panel_heights(h)
        self._schedule_save_geometry()

    def _schedule_save_geometry(self, delay_ms: int = 600) -> None:
        """창 위치 저장을 잠시 미룬다 (드래그 중 매번 파일을 쓰지 않게)."""
        job = self._geometry_job
        if job is not None:
            try:
                self.root.after_cancel(job)
            except Exception:
                pass
        try:
            self._geometry_job = self.root.after(delay_ms, self._save_geometry)
        except Exception:
            self._geometry_job = None
            self._save_geometry()

    def _save_geometry(self) -> None:
        """지금 창 위치·크기를 gui_state.json 에 저장한다."""
        self._geometry_job = None
        pending = self._pending_geometry
        if pending and pending[0] > 1 and pending[1] > 1:
            w, h, x, y = pending
        else:
            try:
                w = int(self.root.winfo_width())
                h = int(self.root.winfo_height())
            except Exception:
                w, h = self._geometry[0], self._geometry[1]
            x, y = self._current_window_origin()
        if w <= 1 or h <= 1:
            w, h, _x, _y = self._geometry
        self._pending_geometry = (w, h, x, y)
        self._geometry = (w, h, x, y)
        update_state(
            {
                "window_x": int(x), "window_y": int(y),
                "window_w": int(w), "window_h": int(h),
                "geometry": f"{int(w)}x{int(h)}+{int(x)}+{int(y)}",
            },
            self.state_path,
        )

    def _apply_topmost(self) -> None:
        try:
            self.root.attributes("-topmost", bool(self.always_on_top))
        except Exception:
            pass

    def _apply_window_icon(self) -> None:
        """메인 창 아이콘: Windows iconbitmap(영문 경로 보험) + iconphoto — 참조를 인스턴스에 보관.

        v2.2: 작업표시줄 기본 파이썬(idx) 아이콘 문제를 막기 위해 iconbitmap 과 iconphoto 를
        둘 다 적용하고, PhotoImage 가 가비지 컬렉션되지 않게 self._icon_photo 에 둔다.
        """
        try:
            self._icon_photo = apply_icon_to_window(self.root, self.icon_ico, self.icon_png)
        except Exception:
            self._icon_photo = None
        self._window_icon = self._icon_photo
        self._header_icon = self._icon_photo

    def _update_window_rect(self) -> None:
        """v2.5.1 — 자기 영역 마스킹 완전 폐지: 항상 빈 제외 목록을 엔진에 넘긴다.

        v2.2~v2.5.0 은 지금 보이는 창(메인 창 또는 미니 위젯)의 화면 좌표를 exclude_rects /
        window_rect 로 넘겨 그 자리를 화면에서 검게 지웠다(마스킹). 그러면 위젯 위에 겹쳐
        뜬 배달앱 주문 팝업의 버튼까지 지워져 주문을 놓친다(2027-01-01 배민 실전 사례).
        이제 메인 창·미니 위젯 모두, always_on_top 이든 위젯 모드든, 어떤 경우에도 화면을
        마스킹하지 않는다. 호출부(창 이동 · 위젯 전환 · 테마 변경 등)는 그대로 두어도 안전하게
        빈 목록으로 초기화된다.
        """
        try:
            setter = getattr(self.engine, "set_exclude_rects", None)
            if callable(setter):
                setter([])
            self.engine.window_rect = None
        except Exception:
            pass

    # ----- 설정 동기화 -----
    def _sync_from_engine(self) -> None:
        self.dry_run = bool(self.engine.dry_run)
        self.restore_mouse = bool(self.engine.restore_mouse)
        if self.engine.apps:
            self.enabled = {app.key: bool(app.enabled) for app in self.engine.apps}
        self.counts = template_counts(self.templates_dir)

    def _load_config_values(self) -> None:
        try:
            cfg = self.core.load_json_config(self.config_path)
        except Exception:
            cfg = {}
        self.common_settings = get_common_settings(cfg)
        self.app_conf = get_app_confidences(cfg)

    # ----- 글자 줄바꿈 폭 (v2.3.2) -----
    def _card_wrap_width(self, scrollbar: bool = False) -> int:
        """카드 안쪽에서 글자가 들어갈 수 있는 실제 폭(px).

        창 폭에서 좌우 바깥 여백(px(10)×2) · (설정 패널이면 스크롤바 px(10)) · 카드 테두리 2 ·
        카드 안쪽 좌우 여백(px(12)×2) · 안전 여백 px(6)을 뺀 값이다. 배율에 따라 창·여백·글꼴이
        함께 커지므로 어느 배율에서도 설명 라벨이 오른쪽에서 잘리지 않고 자연스럽게 줄바꿈된다.
        """
        try:
            w = int(round(BASE_WINDOW_W * float(self.scale) * self.ui_factor))
        except Exception:
            w = int(getattr(self, "base_w", BASE_WINDOW_W) or BASE_WINDOW_W)
        margin = self.px(10) * 2 + 2 + self.px(12) * 2 + self.px(6)
        if scrollbar:
            margin += self.px(10)
        return max(self.px(96), w - margin)

    def _settings_wrap_width(self) -> int:
        """설정 패널(스크롤바 포함) 카드 안 글자 폭."""
        return self._card_wrap_width(scrollbar=True)

    def _wrap_label(self, label, width=None, justify: str = "left"):
        """설명·힌트 라벨에 wraplength·justify 를 적용한다 (v2.3.2)."""
        try:
            label.configure(wraplength=int(self._settings_wrap_width() if width is None else width),
                            justify=justify)
        except Exception:
            pass
        return label

    # ----- UI 구성 -----
    def _card(self, parent, expand: bool = False):
        pal = self.pal
        frame = tk.Frame(parent, bg=pal["card"], bd=0,
                         highlightthickness=1, highlightbackground=pal["card_border"],
                         highlightcolor=pal["card_border"])
        frame.pack(fill="both" if expand else "x", expand=bool(expand), pady=(self.px(6), 0))
        inner = tk.Frame(frame, bg=pal["card"])
        inner.pack(fill="both", expand=True, padx=self.px(12), pady=self.px(9))
        return inner

    def _flat_button(self, parent, text, command, font, bg, fg, hover_bg, hover_fg, **kw):
        kw.setdefault("padx", self.px(8))
        return tk.Button(
            parent, text=text, command=command, font=font,
            bg=bg, fg=fg, activebackground=hover_bg, activeforeground=hover_fg,
            relief="flat", bd=0, highlightthickness=0, cursor="hand2", takefocus=0, **kw,
        )

    def _section_title(self, parent, text, hint=None):
        pal = self.pal
        row = tk.Frame(parent, bg=pal["card"])
        row.pack(fill="x")
        tk.Label(row, text=text, bg=pal["card"], fg=pal["text_dim"],
                 font=self._f(8, "bold")).pack(side="left")
        if hint:
            # v2.3.2: 힌트도 오른쪽에서 잘리지 않게 줄바꿈 폭을 준다 (제목 자리 빼고)
            hint_lbl = tk.Label(row, text=hint, bg=pal["card"], fg=pal["text_faint"],
                                font=self._f(8), justify="left",
                                wraplength=max(self.px(60), int(self._settings_wrap_width() * 0.55)))
            hint_lbl.pack(side="right")
        return row

    def _build_ui(self) -> None:
        pal = self.pal
        root = self.root
        root.configure(bg=pal["window"])
        # v2.5.4: 테마·배율을 바꿔 화면을 다시 그리면 열린 캡처 안내 창도 새 색에 맞춰 다시 열 수 있게 닫는다
        _guide = getattr(self, "guide_win", None)
        if _guide is not None:
            try:
                _guide.close()
            except Exception:
                pass
        self.guide_win = None
        widget_win = getattr(getattr(self, "widget", None), "win", None)
        for child in list(root.winfo_children()):
            # v2.2: 위젯 Toplevel 은 root 의 자식이므로 테마·배율을 바꿔도 파괴하지 않는다
            # v2.4.2: Tk 가 winfo_children() 에서 같은 Toplevel 을 다른 래퍼 객체로 돌려줄 때
            #   is 비교만으로는 부족해 위젯 창이 함께 파괴됐다([위젯(최소화)] 먹통의 원인).
            #   객체(is) + Tk 경로 문자열(str) 둘 다로 지킨다.
            if widget_win is not None:
                try:
                    if child is widget_win or str(child) == str(widget_win):
                        continue
                except Exception:
                    pass
            try:
                child.destroy()
            except Exception:
                pass
        # v2.4.2: 위젯 창이 어떤 이유로 파괴됐으면 죽은 참조를 그대로 두지 않는다
        # (다음 [위젯(최소화)] 때 _ensure_widget() 이 winfo_exists() 로 감지해 새로 만든다)
        if getattr(self, "widget", None) is not None and not self._widget_window_alive():
            self._drop_widget("rebuild")
            if getattr(self, "widget_mode", False):
                # 위젯이 없는데 위젯 모드로 남아 있으면 또 먹통이 된다 → 메인 창으로 복구
                self.widget_mode = False
                try:
                    self.root.deiconify()
                except Exception:
                    pass
        self.app_switches = {}
        self.app_count_labels = {}
        self.app_conf_sliders = {}
        self.app_conf_labels = {}
        self.common_sliders = {}
        self.common_value_labels = {}
        self._slider_widgets = {}
        self._log_font_size = log_font_size_for(self.ui_scale_pct)   # v2.3: 배율별 로그 글꼴
        self._log_line_h = log_line_height_for(self._log_font_size)
        self._shown_log_lines = None   # v2.4.1: 새 Text 위젯 — 보이는 줄 수 다시 추적
        self.lock_btn = None
        self.lock_status_lbl = None
        self.widget_btn = None
        self.preset_buttons = {}
        self.test_btn = None
        self.live_btn = None
        # v2.3: 설정을 접으면 설정 안(배달앱 감시·테마·업데이트 포함)의 위젯 참조를 지운다
        # (파괴된 위젯을 잠금 상태 갱신 때 건드리지 않게)
        for _name in ("ui_scale_slider", "scale_value_lbl", "pin_switch",
                      "desktop_switch", "startup_switch",
                      "minimize_to_widget_switch",
                      "test_btn", "live_btn", "refresh_btn", "capture_btn", "guide_btn",
                      "update_btn", "update_status_lbl", "runtime_lbl",
                      "theme_dark_btn", "theme_light_btn"):
            if hasattr(self, _name):
                delattr(self, _name)
        self.lock_btn = None
        self.lock_status_lbl = None
        self.widget_btn = None

        # ---- 1) 고정 상단: 헤더 · [위젯][잠금] · 상태 카드 · 설정 열기/접기 ----
        #      v2.3.1: 이 4줄은 스크롤하지 않는 바깥 고정 프레임에 두어, 설정에서 무엇을
        #      내려도 화면 맨 위에 항상 그대로 보인다 (설정 접기 ▲ 도 언제나 누를 수 있다).
        self.top_area = tk.Frame(root, bg=pal["window"])
        self.top_area.pack(side="top", fill="x")
        outer = tk.Frame(self.top_area, bg=pal["window"])
        outer.pack(fill="x", padx=self.px(10), pady=self.px(8))
        self.fixed_outer = outer

        self._build_header(outer)
        self._build_quick_bar(outer)
        self._build_status_card(outer)
        self._build_settings_toggle(outer)

        # ---- 2) 설정 펼침 영역: 여기만 Canvas + Scrollbar 로 스크롤한다 ----
        self.settings_area = tk.Frame(root, bg=pal["window"])
        self.cards_canvas = tk.Canvas(self.settings_area, bg=pal["window"], highlightthickness=0, bd=0,
                                      height=1)
        self.canvas = self.cards_canvas  # 이전 이름 호환(스크롤)
        try:
            self.vbar = tk.Scrollbar(
                self.settings_area, orient="vertical", command=self.cards_canvas.yview,
                width=self.px(10), bg=pal["scroll_thumb"], troughcolor=pal["scroll_trough"],
                activebackground=pal["scroll_active"], highlightthickness=0, bd=0,
                relief="flat",
            )
            self.vbar.pack(side="right", fill="y")
        except Exception:
            self.vbar = None
        self.cards_canvas.pack(side="left", fill="both", expand=True)
        try:
            self.cards_canvas.configure(yscrollcommand=self.vbar.set if self.vbar is not None else None)
        except Exception:
            pass
        self.inner = tk.Frame(self.cards_canvas, bg=pal["window"])
        self._inner_id = self.cards_canvas.create_window((0, 0), window=self.inner, anchor="nw")
        try:
            self.inner.bind("<Configure>", self._on_inner_configure)
            self.cards_canvas.bind("<Configure>", self._on_canvas_configure)
            bind_all = getattr(self.root, "bind_all", None)
            if callable(bind_all):
                bind_all("<MouseWheel>", self._on_mousewheel)
                bind_all("<Button-4>", self._on_mousewheel)
                bind_all("<Button-5>", self._on_mousewheel)
            else:
                self.cards_canvas.bind("<MouseWheel>", self._on_mousewheel)
        except Exception:
            pass

        if self.settings_open:
            # 설정이 펼쳐졌을 때만 스크롤 영역을 화면에 올린다 (접힘: 자리 차지 0)
            self.settings_area.pack(side="top", fill="x", padx=self.px(10),
                                    pady=(0, self.px(2)))
            settings_outer = tk.Frame(self.inner, bg=pal["window"])
            settings_outer.pack(fill="both", expand=True, padx=0, pady=self.px(2))
            # v2.3.1 설정 펼침 순서 — 자주 쓰는 것부터, [배달앱 감시]는 맨 밑
            #   1) 화면 설정(UI 배율) → 2) 화면 테마 → 3) 자동 클릭 설정 → 4) 앱별 일치율
            #   → 5) 편의 기능 → 6) 배달앱 감시(맨 밑)
            #   (v2.3.2: 업데이트 확인은 헤더 오른쪽으로 올라가서 설정 안 카드는 뺐다)
            self._build_scale_card(settings_outer)
            self._build_theme_card(settings_outer)
            self._build_time_card(settings_outer)
            self._build_confidence_card(settings_outer)
            self._build_options_card(settings_outer)
            self._build_apps_card(settings_outer)

        # ---- 4) 맨 아래: 제작자 표기 푸터 (v2.5.0) — 최근 기록 카드 바로 아래 ----
        self._build_footer(root)

        # ---- 3) 아래: 최근 기록 (남는 세로 공간을 그대로 채움) ----
        self.log_area = tk.Frame(root, bg=pal["window"])
        self.log_area.pack(side="top", fill="both", expand=True, padx=self.px(10),
                           pady=(0, self.px(8)))
        self._build_log_card(self.log_area)

    def _build_header(self, outer) -> None:
        """1줄 헤더 (v2.3.2) — 왼쪽: 아이콘 · 주문자동수락 · v2.3.2 / 오른쪽: [업데이트 확인] + 상태 문구.

        v2.3 에서는 헤더에 버튼을 하나도 두지 않았는데, v2.3.2 에서 사장님이 요청하신 대로
        오른쪽에 [업데이트 확인] 버튼을 작게 두고 그 밑에 상태 문구(현재 최신 버전입니다 /
        업데이트가 필요합니다 / 확인 중... / 확인 실패)를 2줄로 쌓습니다. 왼쪽 제목·버전과
        오른쪽 스택을 side=left / side=right 로 갈라 놓아 겹치지 않습니다.
        """
        pal = self.pal
        header = tk.Frame(outer, bg=pal["window"])
        header.pack(fill="x", padx=self.px(2), pady=(0, self.px(2)))
        self.header = header

        if self._header_icon is not None:
            tk.Label(header, image=self._header_icon, bg=pal["window"]).pack(
                side="left", padx=(0, self.px(6)))
        else:
            tk.Label(header, text="✓", bg=pal["window"], fg=pal["emerald"],
                     font=self._f(15, "bold")).pack(side="left", padx=(0, self.px(6)))

        tk.Label(header, text=APP_NAME, bg=pal["window"], fg=pal["text"],
                 font=self._f(13, "bold")).pack(side="left")
        self.version_lbl = tk.Label(header, text=self._version_short(), bg=pal["window"],
                                    fg=pal["amber"], font=self._f(8, "bold"))
        self.version_lbl.pack(side="left", padx=(self.px(5), 0), pady=(self.px(4), 0))

        # ---- 오른쪽: [업데이트 확인] 버튼 + 그 밑에 상태 문구 (v2.3.2) ----
        right_box = tk.Frame(header, bg=pal["window"])
        right_box.pack(side="right", anchor="ne")
        self.header_right = right_box
        self.update_btn = self._flat_button(
            right_box, "업데이트 확인", self.check_update, self._f(8, "bold"),
            pal["secondary"], pal["text"], pal["secondary_hover"], pal["text"],
            padx=self.px(6), pady=self.px(3),
        )
        self.update_btn.pack(side="top", anchor="e")
        self.update_status_lbl = tk.Label(
            right_box, text=self.update_status_text, bg=pal["window"], fg=pal["text_dim"],
            font=self._f(7), anchor="e", justify="right",
            wraplength=max(self.px(70), int(self._card_wrap_width() * 0.48)),
        )
        self.update_status_lbl.pack(side="top", anchor="e", pady=(self.px(2), 0))

    def _build_quick_bar(self, outer) -> None:
        """2줄 전용 빠른 버튼 바 (v2.3) — [위젯] · [🔓 잠금] 두 버튼만 50:50.

        grid uniform="bar" 로 두 칸 폭을 똑같이 맞춥니다. 100%~200% 어느 배율에서도
        글자가 잘리거나 다른 버튼과 겹치지 않습니다.
        · 잠금 중에도 이 두 버튼은 누를 수 있습니다 (위젯 전환은 잠금을 건드리지 않음).
        · [🔓 잠금] → 잠긴 뒤에는 [🔒 잠금 해제] (앰버 강조)로 바뀝니다.
        """
        pal = self.pal
        locked = bool(self.ui_locked)
        bar = tk.Frame(outer, bg=pal["window"])
        bar.pack(fill="x", padx=self.px(2), pady=(self.px(4), 0))
        self.quick_bar = bar
        try:
            bar.grid_columnconfigure(0, weight=1, uniform="bar")
            bar.grid_columnconfigure(1, weight=1, uniform="bar")
        except Exception:
            pass

        # 바탕화면 미니 위젯 전환 — 잠금 중에도 누를 수 있다 (화면 잠금은 그대로 유지)
        # v2.3.2: 글자를 [위젯(최소화)] 로 바꿈 — 100%~200% 어느 배율에서도 50:50 칸에 넉넉히 들어간다
        self.widget_btn = self._flat_button(
            bar, WIDGET_BUTTON_TEXT, self.enter_widget_mode, self._f(10, "bold"),
            pal["secondary"], pal["text"], pal["secondary_hover"], pal["text"],
            padx=self.px(6), pady=self.px(7),
        )
        self.widget_btn.grid(row=0, column=0, sticky="ew", padx=(0, self.px(3)))

        # 화면 잠금 버튼 — 잠금 중에도 항상 클릭 가능한 유일한 컨트롤
        self.lock_btn = self._flat_button(
            bar,
            "🔒 잠금 해제" if locked else "🔓 잠금",
            self.toggle_lock,
            self._f(10, "bold"),
            pal["amber"] if locked else pal["secondary"],
            pal["amber_text"] if locked else pal["text"],
            pal["amber_hover"] if locked else pal["secondary_hover"],
            pal["amber_text"] if locked else pal["text"],
            padx=self.px(6), pady=self.px(7),
        )
        self.lock_btn.grid(row=0, column=1, sticky="ew", padx=(self.px(3), 0))

    def _version_short(self) -> str:
        """헤더에 표시할 버전 (예: v2.3.0) — gui.pyw 자체 버전."""
        return "v" + APP_VERSION

    def _build_status_card(self, outer) -> None:
        """상태·제어 카드 (v2.4 개편).

        [상태 배지 · 러닝타임 · 오늘 자동 접수 건 · 초기화]
        [ 큰 일시정지 / 감시 시작 버튼 ]
        [ 🔥 바쁜 매장 ] [ ⚖️ 기본 권장 ] [ 🛡️ 안정형 ]  ← 원터치 프리셋 3버튼 (50:50:50)
        (v2.4: [테스트 모드] | [실전 모드] 버튼은 [설정 열기] 안 [자동 클릭 설정] 카드 맨 위로 이동)
        """
        pal = self.pal
        card = self._card(outer)

        row = tk.Frame(card, bg=pal["card"])
        row.pack(fill="x")
        self.badge = StatusBadge(row, pal, self._f(10, "bold"), scale=self.ui_factor)
        self.badge.pack(side="left")
        # v2.3.2: 배지 바로 옆에 러닝타임 (0H 05M) · (1H 36M) — v2.4: 누적 시간을 항상 표시
        self.runtime_lbl = tk.Label(row, text=self._runtime_text(), bg=pal["card"],
                                    fg=pal["text_dim"], font=self._f(8, "bold"))
        self.runtime_lbl.pack(side="left", padx=(self.px(5), 0))
        self.reset_btn = self._flat_button(
            row, "초기화", self.reset_count, self._f(8),
            pal["secondary"], pal["text_dim"], pal["secondary_hover"], pal["text"],
            padx=self.px(6), pady=self.px(1),
        )
        self.reset_btn.pack(side="right")
        self.count_lbl = tk.Label(row, text="0", bg=pal["card"], fg=pal["text"],
                                  font=self._f(15, "bold"))
        self.count_lbl.pack(side="right", padx=(self.px(3), self.px(2)))
        tk.Label(row, text="건", bg=pal["card"], fg=pal["text_dim"],
                 font=self._f(8)).pack(side="right")
        tk.Label(row, text="오늘 자동 접수", bg=pal["card"], fg=pal["text_dim"],
                 font=self._f(8)).pack(side="right", padx=(0, self.px(4)))

        self.main_btn = tk.Button(
            card, text="", command=self.toggle_running, font=self._f(11, "bold"),
            bg=pal["emerald"], fg=pal["emerald_text"], activebackground=pal["emerald_hover"],
            activeforeground=pal["emerald_text"], disabledforeground=pal["text_dim"],
            relief="flat", bd=0, highlightthickness=0, cursor="hand2",
            pady=self.px(6), takefocus=0,
        )
        self.main_btn.pack(fill="x", pady=(self.px(8), 0))

        # ---- v2.4: 원터치 프리셋 3종 — 일시정지 바로 아래, 50:50:50 균등 grid ----
        preset_bar = tk.Frame(card, bg=pal["card"])
        preset_bar.pack(fill="x", pady=(self.px(5), 0))
        self.preset_bar = preset_bar
        self.preset_buttons = {}
        try:
            for i in range(len(PRESETS)):
                preset_bar.grid_columnconfigure(i, weight=1, uniform="preset")
        except Exception:
            pass
        for i, preset in enumerate(PRESETS):
            key = preset["key"]
            btn = self._flat_button(
                preset_bar, preset["label"],
                (lambda k=key: self.apply_preset(k)),
                self._f(8, "bold"), pal["secondary"], pal["text"],
                pal["secondary_hover"], pal["text"],
                padx=self.px(3), pady=self.px(5),
            )
            left_pad = 0 if i == 0 else self.px(2)
            right_pad = 0 if i == len(PRESETS) - 1 else self.px(2)
            btn.grid(row=0, column=i, sticky="ew", padx=(left_pad, right_pad))
            self.preset_buttons[key] = btn
        self._apply_preset_styles()

        # 잠금 중 안내 문구 (잠금일 때만 표시)
        self.lock_status_lbl = tk.Label(
            card,
            text="🔒 화면 잠금됨 (오조작 방지)  —  풀려면 위의 [🔒 잠금 해제]" if self.ui_locked else "",
            bg=pal["card"], fg=pal["amber"], font=self._f(8, "bold"), anchor="w",
            justify="left", wraplength=self._card_wrap_width(),
        )
        if self.ui_locked:
            self.lock_status_lbl.pack(fill="x", pady=(self.px(5), 0))

    def _build_apps_card(self, outer) -> None:
        pal = self.pal
        card = self._card(outer)
        head = self._section_title(card, "배달앱 감시")
        self.refresh_btn = self._flat_button(
            head, "새로고침", self.refresh_templates, self._f(8),
            pal["secondary"], pal["text_dim"], pal["secondary_hover"], pal["text"],
            padx=self.px(6), pady=self.px(1),
        )
        self.refresh_btn.pack(side="right")
        rows = tk.Frame(card, bg=pal["card"])
        rows.pack(fill="x", pady=(self.px(3), 0))
        for key, label in APP_DEFS:
            r = tk.Frame(rows, bg=pal["card"])
            r.pack(fill="x", pady=self.px(1))
            count_lbl = tk.Label(r, text="", bg=pal["card"], fg=pal["text_dim"], font=self._f(8))
            count_lbl.pack(side="right", padx=(0, self.px(8)))
            switch = ToggleSwitch(r, value=self.enabled.get(key, True),
                                  command=lambda v, k=key: self.set_app_enabled(k, v),
                                  pal=pal, width=self.px(40), height=self.px(20))
            switch.pack(side="right")
            tk.Label(r, text=label, bg=pal["card"], fg=pal["text"],
                     font=self._f(9)).pack(side="left")
            self.app_switches[key] = switch
            self.app_count_labels[key] = count_lbl
        self._render_app_counts()
        # v2.5.4: [버튼 사진 추가/변경] 바로 옆에 [?] 도움말 버튼 — 누르면 별도 캡처 안내 창이 열린다
        capture_row = tk.Frame(card, bg=pal["card"])
        capture_row.pack(fill="x", pady=(self.px(6), 0))
        self.capture_btn = self._flat_button(
            capture_row, "버튼 사진 추가/변경", self.launch_capture, self._f(9),
            pal["secondary"], pal["secondary_fg"], pal["secondary_hover"], pal["text"],
            pady=self.px(4),
        )
        self.capture_btn.pack(side="left", fill="x", expand=True)
        self.guide_btn = self._flat_button(
            capture_row, "?", self.open_capture_guide, self._f(9, "bold"),
            pal["secondary"], pal["secondary_fg"], pal["secondary_hover"], pal["text"],
            padx=self.px(10), pady=self.px(4),
        )
        self.guide_btn.pack(side="left", padx=(self.px(4), 0))

    # ----- v2.5.4: [?] 버튼 사진 캡처 안내 창 -----
    def _capture_guide_path(self) -> Path:
        """안내 그림(assets\\capture-guide.png) 위치 — 설치본은 _MEIPASS, 일반 실행은 프로그램 폴더."""
        try:
            return Path(self.paths.find_resource("assets", CAPTURE_GUIDE_FILE))
        except Exception:
            return ASSETS_DIR / CAPTURE_GUIDE_FILE

    def open_capture_guide(self):
        """[?] 도움말 — 별도 Toplevel 안내 창을 연다. 이미 열려 있으면 그 창을 앞으로 가져온다."""
        guide = getattr(self, "guide_win", None)
        if guide is not None and guide.is_alive():
            guide.bring_to_front()
            return guide
        guide = CaptureGuideWindow(
            self.root, self.pal, image_path=self._capture_guide_path(),
            font_family=self.font_family, scale=self.ui_factor,
            on_close=self._on_capture_guide_closed,
        )
        self.guide_win = guide
        return guide

    def _on_capture_guide_closed(self) -> None:
        self.guide_win = None

    def _build_settings_toggle(self, outer) -> None:
        """설정 열기 ▼ / 설정 접기 ▲ — 고정 상단 맨 아래의 큰 버튼 (v2.3.1: 눈에 띄게).

        글꼴을 키우고 굵게(11pt bold), 강조 테두리(accent)와 밝은 글자색으로 바탕과 대비를
        확 살렸습니다 (다크·라이트 모드 각각 팔레트의 settings_btn_* 색).
        """
        pal = self.pal
        holder = tk.Frame(outer, bg=pal["window"])
        holder.pack(fill="x", pady=(self.px(7), 0))
        self.settings_toggle_holder = holder
        text = "설정 접기 ▲" if self.settings_open else "설정 열기 ▼"
        # 1px 강조 테두리 역할을 하는 바깥 프레임 (Tk Button 은 테두리 색 지정이 어렵다)
        border = tk.Frame(holder, bg=pal["settings_btn_border"])
        border.pack(fill="x")
        self.settings_btn_border = border
        self.settings_btn = self._flat_button(
            border, text, self.toggle_settings, self._f(11, "bold"),
            pal["settings_btn_bg"], pal["settings_btn_fg"],
            pal["settings_btn_hover"], pal["settings_btn_fg"],
            pady=self.px(8),
        )
        self.settings_btn.pack(fill="x", padx=1, pady=1)

    def _build_theme_card(self, outer) -> None:
        """화면 테마 (v2.3) — [다크 모드] | [일반 모드] 버튼을 나란히.

        누르면 즉시 바뀌고 gui_state.json 의 theme 에 저장됩니다.
        이전에는 헤더 오른쪽의 작은 ☀/☾ 버튼이었는데, 다크 모드가 눈에 불편한 사장님도
        있어서 글자로 또렷한 버튼 두 개를 설정 안에 놓았습니다.
        """
        pal = self.pal
        card = self._card(outer)
        self._section_title(card, "화면 테마", "누르면 바로 바뀌고 저장됩니다")
        row = tk.Frame(card, bg=pal["card"])
        row.pack(fill="x", pady=(self.px(4), 0))
        try:
            row.grid_columnconfigure(0, weight=1, uniform="theme")
            row.grid_columnconfigure(1, weight=1, uniform="theme")
        except Exception:
            pass
        dark_on = self.theme == "dark"
        self.theme_dark_btn = self._flat_button(
            row, "다크 모드", lambda: self.set_theme("dark"), self._f(9, "bold"),
            pal["emerald"] if dark_on else pal["secondary"],
            pal["emerald_text"] if dark_on else pal["text_dim"],
            pal["emerald_hover"] if dark_on else pal["secondary_hover"],
            pal["emerald_text"] if dark_on else pal["text"],
            padx=self.px(6), pady=self.px(5),
        )
        self.theme_dark_btn.grid(row=0, column=0, sticky="ew", padx=(0, self.px(3)))
        self.theme_light_btn = self._flat_button(
            row, "일반 모드", lambda: self.set_theme("light"), self._f(9, "bold"),
            pal["secondary"] if dark_on else pal["emerald"],
            pal["text_dim"] if dark_on else pal["emerald_text"],
            pal["secondary_hover"] if dark_on else pal["emerald_hover"],
            pal["text"] if dark_on else pal["emerald_text"],
            padx=self.px(6), pady=self.px(5),
        )
        self.theme_light_btn.grid(row=0, column=1, sticky="ew", padx=(self.px(3), 0))
        tk.Label(card, text="다크 모드 = 어두운 바탕 / 일반 모드 = 밝은 바탕. 고른 테마는 다음 실행 때도 유지됩니다.",
                 bg=pal["card"], fg=pal["text_faint"], font=self._f(7), anchor="w",
                 justify="left", wraplength=self._settings_wrap_width()).pack(
            fill="x", pady=(self.px(3), 0))

    def _build_scale_card(self, outer) -> None:
        pal = self.pal
        card = self._card(outer)
        head = self._section_title(card, "화면 설정", "눈이 불편하면 크게")
        self.scale_value_lbl = tk.Label(
            head, text=f"{self.ui_scale_pct}%", bg=pal["card"], fg=pal["emerald"],
            font=self._f(9, "bold"),
        )
        self.scale_value_lbl.pack(side="right")
        lo, hi, step = UI_SCALE_RANGE
        row = tk.Frame(card, bg=pal["card"])
        row.pack(fill="x", pady=(self.px(4), 0))
        tk.Label(row, text="UI 배율", bg=pal["card"], fg=pal["text"],
                 font=self._f(9)).pack(side="left")
        self.ui_scale_slider = Slider(
            row, from_=lo, to=hi, step=step, value=self.ui_scale_pct,
            command=self._on_ui_scale_slider, pal=pal, width=self.px(200),
            height=self.px(24), fill=pal["emerald"],
        )
        self.ui_scale_slider.pack(side="left", fill="x", expand=True, padx=(self.px(6), 0))
        ticks = tk.Frame(card, bg=pal["card"])
        ticks.pack(fill="x", pady=(self.px(1), 0))
        for step_pct in UI_SCALE_STEPS:
            tk.Label(ticks, text=f"{step_pct}%", bg=pal["card"], fg=pal["text_faint"],
                     font=self._f(7)).pack(side="left", expand=True)
        tk.Label(card, text="5단계로만 커집니다 (100·125·150·175·200%). 글꼴·버튼·창 폭이 함께 커집니다.",
                 bg=pal["card"], fg=pal["text_faint"], font=self._f(7), anchor="w",
                 justify="left", wraplength=self._settings_wrap_width()).pack(
            fill="x", pady=(self.px(2), 0))

    def _build_time_card(self, outer) -> None:
        """자동 클릭 설정 카드 (v2.4).

        맨 위에 [테스트 모드] | [실전 모드] 버튼을 옮겼습니다(평소 실수로 테스트 모드가 되는
        사고 방지 — 평소엔 실전, 처음 세팅할 때만 여기서 바꿉니다).
        시간 슬라이더 3종 아래에는 쉬운 한 줄 설명을 붙입니다(wraplength 적용).
        """
        pal = self.pal
        card = self._card(outer)
        self._section_title(card, "자동 클릭 설정", "공통 시간")

        # ---- v2.4: 모드 버튼 — 메인 화면에서 [설정] 안으로 이동 ----
        mode_row = tk.Frame(card, bg=pal["card"])
        mode_row.pack(fill="x", pady=(self.px(3), self.px(2)))
        tk.Label(mode_row, text="모드", bg=pal["card"], fg=pal["text_dim"],
                 font=self._f(8, "bold")).pack(side="left")
        mode_btns = tk.Frame(mode_row, bg=pal["card"])
        mode_btns.pack(side="left", fill="x", expand=True, padx=(self.px(8), 0))
        try:
            mode_btns.grid_columnconfigure(0, weight=1, uniform="mode")
            mode_btns.grid_columnconfigure(1, weight=1, uniform="mode")
        except Exception:
            pass
        self.test_btn = self._flat_button(
            mode_btns, "테스트 모드", lambda: self.set_mode(True), self._f(9, "bold"),
            pal["amber"], pal["amber_text"], pal["amber"], pal["amber_text"], pady=self.px(3),
        )
        self.test_btn.grid(row=0, column=0, sticky="ew", padx=(0, self.px(3)))
        self.live_btn = self._flat_button(
            mode_btns, "실전 모드", lambda: self.set_mode(False), self._f(9, "bold"),
            pal["secondary"], pal["text_dim"], pal["secondary_hover"], pal["text"],
            pady=self.px(3),
        )
        self.live_btn.grid(row=0, column=1, sticky="ew", padx=(self.px(3), 0))
        self._style_mode_buttons()

        tk.Label(
            card, text="슬라이더를 좌우로 끌어 조절하세요. 바꾸면 바로 저장됩니다.",
            bg=pal["card"], fg=pal["text_faint"], font=self._f(8), anchor="w",
            justify="left", wraplength=self._settings_wrap_width(),
        ).pack(fill="x", pady=(self.px(1), self.px(2)))
        for key, label, (lo, hi, step), unit, color_key, hint in COMMON_SLIDERS:
            value = float(self.common_settings.get(key, DEFAULT_COMMON.get(key, lo)))
            row = tk.Frame(card, bg=pal["card"])
            row.pack(fill="x", pady=(self.px(4), 0))
            line = tk.Frame(row, bg=pal["card"])
            line.pack(fill="x")
            tk.Label(line, text=label, bg=pal["card"], fg=pal["text"],
                     font=self._f(9)).pack(side="left")
            val_lbl = tk.Label(line, text=f"{value:.1f}{unit}", bg=pal["card"],
                               fg=pal[color_key], font=self._f(9, "bold"))
            val_lbl.pack(side="right")
            slider = Slider(
                row, from_=lo, to=hi, step=step, value=value,
                command=(lambda v, final, k=key, lbl=val_lbl, u=unit: self._on_common_slider(k, v, final, lbl, u)),
                pal=pal, width=self.px(260), height=self.px(24), fill=pal[color_key],
            )
            slider.pack(fill="x", pady=(self.px(1), 0))
            self.common_sliders[key] = slider
            self.common_value_labels[key] = val_lbl
            # v2.4: 시간 설정 3종 옆/아래 쉬운 한 줄 설명 (wraplength — 어떤 배율에서도 안 잘림)
            if hint:
                tk.Label(
                    card, text=hint, bg=pal["card"], fg=pal["text_faint"],
                    font=self._f(7), anchor="w", justify="left",
                    wraplength=self._settings_wrap_width(),
                ).pack(fill="x", pady=(self.px(1), 0))

    def _build_confidence_card(self, outer) -> None:
        pal = self.pal
        card = self._card(outer)
        self._section_title(card, "앱별 일치율", "높을수록 엄격")
        tk.Label(
            card, text="버튼을 찾는 기준(0.60 ~ 0.99). 앱마다 따로 조절하고 바로 저장됩니다.",
            bg=pal["card"], fg=pal["text_faint"], font=self._f(8), anchor="w",
            justify="left", wraplength=self._settings_wrap_width(),
        ).pack(fill="x", pady=(self.px(1), self.px(2)))
        lo, hi, step = CONFIDENCE_RANGE
        for key, label in APP_DEFS:
            value = float(self.app_conf.get(key, DEFAULT_COMMON["confidence"]))
            row = tk.Frame(card, bg=pal["card"])
            row.pack(fill="x", pady=self.px(2))
            tk.Label(row, text=label, bg=pal["card"], fg=pal["text"], font=self._f(9),
                     width=self.fs(8, 4), anchor="w").pack(side="left")
            val_lbl = tk.Label(row, text=f"{value:.2f}", bg=pal["card"],
                               fg=pal["emerald"], font=self._f(9, "bold"),
                               width=self.fs(5, 3), anchor="e")
            val_lbl.pack(side="right", padx=(self.px(4), 0))
            slider = Slider(
                row, from_=lo, to=hi, step=step, value=value,
                command=(lambda v, final, k=key, lbl=val_lbl: self._on_app_confidence(k, v, final, lbl)),
                pal=pal, width=self.px(170), height=self.px(24), fill=pal["emerald"],
            )
            slider.pack(side="left", fill="x", expand=True, padx=(self.px(2), 0))
            self.app_conf_sliders[key] = slider
            self.app_conf_labels[key] = val_lbl

    def _build_options_card(self, outer) -> None:
        pal = self.pal
        card = self._card(outer)
        self._section_title(card, "편의 기능")

        def toggle_row(text, value, command, hint=None):
            r = tk.Frame(card, bg=pal["card"])
            r.pack(fill="x", pady=self.px(2))
            switch = ToggleSwitch(r, value=value, command=command, pal=pal,
                                  width=self.px(40), height=self.px(20))
            switch.pack(side="right")
            tk.Label(r, text=text, bg=pal["card"], fg=pal["text"], font=self._f(9),
                     justify="left",
                     wraplength=max(self.px(70), int(self._settings_wrap_width() * 0.60))).pack(side="left")
            if hint:
                tk.Label(r, text=hint, bg=pal["card"], fg=pal["text_faint"],
                         font=self._f(7), justify="left",
                         wraplength=max(self.px(50), int(self._settings_wrap_width() * 0.30))).pack(
                    side="right", padx=(0, self.px(6)))
            return switch

        self.minimize_to_widget_switch = toggle_row("최소화하면 미니 위젯으로",
                                                     self.minimize_to_widget,
                                                     self.set_minimize_to_widget, hint="v2.2")
        # v2.5.4: 아래 3가지는 설정 목록에서 없앴다(기능은 항상 고정 켬/끔).
        #   · 시작 시 바로 위젯(최소화) 모드로 → 항상 끔(항상 일반 창으로 시작)
        #   · 감시 중 자동 화면 잠금            → 항상 켬(auto_lock_on_run = True 고정)
        #   · 클릭 후 마우스 원위치              → 항상 켬(get_restore_mouse() 가 True 고정)
        self.pin_switch = toggle_row("항상 위 고정 (Pin)", self.always_on_top, self.set_topmost)
        self.desktop_switch = toggle_row("바탕화면 아이콘 만들기",
                                         self.shortcut_state["desktop"],
                                         self.set_desktop_shortcut)
        self.startup_switch = toggle_row("컴퓨터 시작 시 자동 실행",
                                         self.shortcut_state["startup"],
                                         self.set_startup_shortcut)
        if not self.shortcut_supported:
            tk.Label(card, text="※ 바로가기 2개는 Windows에서만 만들 수 있습니다.",
                     bg=pal["card"], fg=pal["text_faint"], font=self._f(7), anchor="w",
                     justify="left", wraplength=self._settings_wrap_width()).pack(
                fill="x", pady=(self.px(2), 0))

    # (v2.3.2: _build_update_card 는 없앴다 — [업데이트 확인] 버튼과 상태 문구가 헤더 오른쪽으로 올라갔다)

    def _build_footer(self, parent) -> None:
        """v2.5.0 — 창 맨 아래 작고 깔끔한 제작자 표기 (최근 기록 카드 바로 아래).

        · 글자: CREATOR_LABEL = "제작: Jay27.01.01 · 무단 재배포 금지"
        · 다크·라이트 모두 text_faint 진회색 · 작은 글씨(7pt 기준, 배율 비례)
        · wraplength 로 100~200% 어떤 배율에서도 한 줄 또는 자연 줄바꿈 (오른쪽 잘림 없음)
        """
        pal = self.pal
        self.footer = tk.Frame(parent, bg=pal["window"])
        self.footer.pack(side="bottom", fill="x", padx=self.px(10), pady=(0, self.px(6)))
        wrap = max(self.px(120),
                   int(round(BASE_WINDOW_W * self.scale * self.ui_factor)) - self.px(24))
        self.footer_lbl = tk.Label(
            self.footer, text=CREATOR_LABEL, bg=pal["window"], fg=pal["text_faint"],
            font=self._f(7), anchor="center", justify="center", wraplength=wrap,
        )
        self.footer_lbl.pack(fill="x")

    def _build_log_card(self, parent) -> None:
        """최근 기록 — 창의 아래 영역을 채우는 Text 위젯 (최신 자동 추적).

        v2.3.1: 머리글 오른쪽에 ▲/▼ 버튼과 현재 줄 수를 둔다. 마우스로 창을 늘리고 줄이는
        대신 이 버튼으로만 최근 기록 높이를 1·4·8·12·16·20줄 단계로 바꾼다.
        """
        pal = self.pal
        card = self._card(parent, expand=True)
        head = tk.Frame(card, bg=pal["card"])
        head.pack(fill="x")
        self.log_head = head
        tk.Label(head, text="최근 기록", bg=pal["card"], fg=pal["text_dim"],
                 font=self._f(8, "bold")).pack(side="left")
        # 오른쪽부터 [▼] [N줄] [▲] 순서로 놓는다 (pack side=right 는 먼저 넣은 것이 오른쪽)
        self.log_more_btn = self._flat_button(
            head, "▼", self.increase_log_lines, self._f(9, "bold"),
            pal["secondary"], pal["text"], pal["secondary_hover"], pal["text"],
            padx=self.px(8), pady=self.px(1),
        )
        self.log_more_btn.pack(side="right")
        self.log_lines_lbl = tk.Label(
            head, text=f"{self.log_visible_lines}줄", bg=pal["card"], fg=pal["text_dim"],
            font=self._f(8, "bold"), width=self.fs(9, 6),
        )
        self.log_lines_lbl.pack(side="right", padx=self.px(4))
        self.log_less_btn = self._flat_button(
            head, "▲", self.decrease_log_lines, self._f(9, "bold"),
            pal["secondary"], pal["text"], pal["secondary_hover"], pal["text"],
            padx=self.px(8), pady=self.px(1),
        )
        self.log_less_btn.pack(side="right")

        log_box = tk.Frame(card, bg=pal["inset"])
        log_box.pack(fill="both", expand=True, pady=(self.px(4), 0))
        self.log_text = tk.Text(
            log_box, height=MINI_LOG_LINES, bg=pal["inset"], fg=pal["log_info"],
            font=self._log_font(), relief="flat", bd=0, highlightthickness=0,
            wrap="word", state="disabled", padx=self.px(6), pady=self.px(4), insertwidth=0,
        )
        self.log_text.pack(side="left", fill="both", expand=True)
        self.log_bar = tk.Scrollbar(
            log_box, orient="vertical", command=self._on_log_scrollbar, width=self.px(10),
            bg=pal["scroll_thumb"], troughcolor=pal["scroll_trough"],
            activebackground=pal["scroll_active"], highlightthickness=0, bd=0, relief="flat",
        )
        try:
            self.log_text.configure(yscrollcommand=self.log_bar.set)
        except Exception:
            pass
        self.log_bar.pack(side="right", fill="y")
        # v2.4: 마우스 휠도 직접 받아 줄 단위로 스냅한다
        for _seq in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            try:
                self.log_text.bind(_seq, self._on_log_mousewheel)
            except Exception:
                pass
        for level in ("accept", "test", "error", "info"):
            try:
                self.log_text.tag_configure(
                    level, foreground=pal.get(f"log_{level}", pal["log_info"]))
            except Exception:
                pass
        self.log_labels = []


    # ----- 스크롤 -----
    def _sync_scrollregion(self) -> None:
        try:
            box = self.canvas.bbox("all")
            if box:
                self.canvas.configure(scrollregion=box)
        except Exception:
            pass

    def _on_inner_configure(self, _event=None) -> None:
        self._sync_scrollregion()

    def _on_canvas_configure(self, event) -> None:
        try:
            width = int(getattr(event, "width", 0) or 0)
            if width > 0:
                self.canvas.itemconfigure(self._inner_id, width=width)
        except Exception:
            pass
        self._sync_scrollregion()

    def _on_mousewheel(self, event) -> str:
        """마우스 휠 — 설정 영역 위에 있을 때만 설정 내용만 스크롤한다 (v2.3.1).

        · 설정이 접혀 있으면 아무것도 하지 않는다 (최근 기록이 기본대로 휠을 받는다).
        · 설정 영역 밖(고정 상단·최근 기록) 위에서 굴리면 여기서 가로채지 않고 None 을
          돌려줘 최근 기록이 그대로 스크롤되게 둔다.
        """
        if not getattr(self, "settings_open", False):
            return None
        if not self._event_over_settings(event):
            return None
        try:
            num = getattr(event, "num", None)
            if num == 4:
                delta = -1
            elif num == 5:
                delta = 1
            else:
                delta = -1 if getattr(event, "delta", 0) > 0 else 1
            self.canvas.yview_scroll(delta, "units")
        except Exception:
            pass
        return "break"

    def _event_over_settings(self, event) -> bool:
        """마우스 휠 이벤트가 설정 스크롤 영역 위에서 났는지."""
        canvas = getattr(self, "cards_canvas", None)
        if canvas is None:
            return False
        widget = getattr(event, "widget", None)
        inner = getattr(self, "inner", None)
        node = widget
        while node is not None:
            if node is canvas or (inner is not None and node is inner):
                return True
            node = getattr(node, "master", None)
        try:
            x_root = int(getattr(event, "x_root", None))
            y_root = int(getattr(event, "y_root", None))
            cx = int(canvas.winfo_rootx())
            cy = int(canvas.winfo_rooty())
            cw = int(canvas.winfo_width())
            ch = int(canvas.winfo_height())
            if cw > 1 and ch > 1 and cx <= x_root < cx + cw and cy <= y_root < cy + ch:
                return True
        except Exception:
            pass
        return False

    def _log_total_lines(self) -> int:
        """최근 기록 Text 의 전체 줄 수 (스냅 스크롤 계산용)."""
        widget = getattr(self, "log_text", None)
        if widget is None:
            return max(1, len(getattr(self, "log_lines", []) or []))
        try:
            index = widget.index("end-1c")
            total = int(str(index).split(".")[0])
            if total > 0:
                return total
        except Exception:
            pass
        return max(1, len(getattr(self, "log_lines", []) or []))

    def _snap_log_scroll(self, *_args) -> None:
        """최근 기록 스크롤을 항상 온전한 한 줄 경계에 맞춘다 (v2.4 줄 단위 스냅 스크롤).

        · 맨 아래를 보고 있으면 맨 밑(1.0) 그대로 — 마지막 줄이 온전히 보이게
        · 아니면 맨 위 줄을 정수 줄 위치(top / 전체줄수)로 맞춰 반 줄 잘림을 없앤다
        """
        widget = getattr(self, "log_text", None)
        if widget is None:
            return
        try:
            total = int(self._log_total_lines())
            if total <= 1:
                return
            view = widget.yview()
            first = float(view[0])
            if first >= 0.999:
                widget.yview_moveto(1.0)
                return
            top = int(round(first * total))
            top = max(0, min(total - 1, top))
            widget.yview_moveto(top / float(total))
        except Exception:
            pass

    def _on_log_scrollbar(self, *args) -> None:
        """최근 기록 세로 스크롤바 명령 — 스크롤 뒤 항상 줄 경계로 스냅한다 (v2.4)."""
        widget = getattr(self, "log_text", None)
        if widget is None:
            return
        try:
            widget.yview(*args)
        except Exception:
            return
        self._snap_log_scroll()

    def _on_log_mousewheel(self, event):
        """최근 기록 위 마우스 휠 — 한 줄 단위로 움직이고 줄 경계에 스냅한다 (v2.4)."""
        if getattr(self, "settings_open", False) and self._event_over_settings(event):
            return None
        widget = getattr(self, "log_text", None)
        if widget is None:
            return None
        try:
            num = getattr(event, "num", None)
            if num == 4:
                delta = -1
            elif num == 5:
                delta = 1
            else:
                delta = -1 if getattr(event, "delta", 0) > 0 else 1
            widget.yview_scroll(delta, "units")
        except Exception:
            return "break"
        self._snap_log_scroll()
        return "break"

    def _scroll_log_to_bottom(self) -> None:
        """최근 기록을 맨 밑(가장 최신 기록)으로 내린다 (v2.4.1)."""
        widget = getattr(self, "log_text", None)
        if widget is None:
            return
        try:
            widget.see("end")
        except Exception:
            pass
        try:
            widget.yview_moveto(1.0)
        except Exception:
            pass
        self._following_log = True

    def _schedule_after_idle(self, fn) -> None:
        """fn 을 Tk 유휴 시간(after_idle)에 예약한다 — after_idle 이 없는 환경은 after(0)."""
        try:
            after_idle = getattr(self.root, "after_idle", None)
            if callable(after_idle):
                after_idle(fn)
                return
        except Exception:
            pass
        try:
            self.root.after(0, fn)
        except Exception:
            pass

    def _pin_log_to_latest(self) -> None:
        """최근 기록을 항상 최신(맨 밑)으로 고정한다 — 지금 즉시 + after_idle 뒤 한 번 더 (v2.4.1).

        Tk 는 UI 배율·글꼴·창/위젯 높이가 바뀌면 Text 의 보기를 맨 위로 되돌릴 수 있어서,
        다시 그린 직후(see("end") + yview_moveto(1.0))와 after_idle 예약분을 둘 다 부른다.
        """
        self._scroll_log_to_bottom()
        self._schedule_after_idle(self._scroll_log_to_bottom)

    def _remember_scroll(self) -> None:
        try:
            view = self.canvas.yview()
            self._scroll_pos = float(view[0])
        except Exception:
            pass

    def _restore_scroll(self) -> None:
        try:
            if not self.settings_open:
                self._scroll_pos = 0.0
            if self._scroll_pos > 0:
                self.canvas.yview_moveto(self._scroll_pos)
        except Exception:
            pass

    # ----- 표시 갱신 -----
    def _render_app_counts(self) -> None:
        pal = self.pal
        for key, _label in APP_DEFS:
            n = int(self.counts.get(key, 0))
            lbl = self.app_count_labels.get(key)
            sw = self.app_switches.get(key)
            if lbl is not None:
                if n <= 0:
                    lbl.configure(text="0장 · 사진 없음", fg=pal["amber"])
                else:
                    lbl.configure(text=f"{n}장", fg=pal["text_dim"])
            if sw is not None:
                sw.set(self.enabled.get(key, True))

    def _style_mode_buttons(self) -> None:
        pal = self.pal
        test_btn = getattr(self, "test_btn", None)
        live_btn = getattr(self, "live_btn", None)
        if test_btn is None or live_btn is None:
            return  # v2.4: 모드 버튼은 [설정] 안에 있어 설정이 접히면 없다
        if self.dry_run:
            test_btn.configure(bg=pal["amber"], fg=pal["amber_text"],
                               activebackground=pal["amber"], activeforeground=pal["amber_text"])
            live_btn.configure(bg=pal["secondary"], fg=pal["text_dim"],
                               activebackground=pal["secondary_hover"],
                               activeforeground=pal["text"])
        else:
            test_btn.configure(bg=pal["secondary"], fg=pal["text_dim"],
                               activebackground=pal["secondary_hover"],
                               activeforeground=pal["text"])
            live_btn.configure(bg=pal["emerald"], fg=pal["emerald_text"],
                               activebackground=pal["emerald_hover"],
                               activeforeground=pal["emerald_text"])

    def _update_badge(self) -> None:
        pal = self.pal
        badge = getattr(self, "badge", None)
        if badge is None:
            return
        if self.capture_proc is not None:
            text, bg, fg, dot = ("캡처 중", pal["badge_neutral"], pal["badge_neutral_text"],
                                 pal.get("badge_neutral_dot"))
        elif not self.running:
            # 일시정지 — 앞 동그라미 빨간색
            text, bg, fg, dot = ("일시정지", pal["badge_paused_bg"], pal["badge_paused_text"],
                                 pal["badge_paused_dot"])
        elif self.dry_run:
            # v2.4: 테스트 모드 — 앞 동그라미 앰버, '테스트 중'으로 확실하게
            text, bg, fg, dot = ("테스트 중", pal["badge_test_bg"], pal["badge_test_text"],
                                 pal["badge_test_dot"])
        else:
            # 감시 중 — 앞 동그라미 선명한 초록
            text, bg, fg, dot = ("감시 중", pal["badge_live_bg"], pal["badge_live_text"],
                                 pal["badge_live_dot"])
        badge.set(text, bg, fg, dot=dot)
        # v2.2: 위젯을 띄워 두었으면 상태등·글자도 같이 바뀌게
        try:
            self._sync_widget()
        except Exception:
            pass
        # v2.3.2: 상태가 바뀌면 러닝타임 라벨도 바로 맞춘다
        try:
            self._update_runtime_label()
        except Exception:
            pass

    # ----- 러닝타임 (v2.3.2 · v2.4 누적 방식) -----
    def _start_runtime_timing(self) -> None:
        """실전 모드 + 감시 중일 때 러닝타임이 흐르기 시작한다 (이미 흐르고 있으면 유지)."""
        if getattr(self, "_run_started_at", None) is None:
            self._run_started_at = time.monotonic()

    def _pause_runtime_timing(self) -> None:
        """일시정지·테스트 모드 전환 시 경과 시간을 _run_elapsed_accum 에 저장하고 멈춘다."""
        start = getattr(self, "_run_started_at", None)
        if start is not None:
            try:
                self._run_elapsed_accum = float(getattr(self, "_run_elapsed_accum", 0.0) or 0.0) \
                    + max(0.0, time.monotonic() - float(start))
            except (TypeError, ValueError):
                pass
            self._run_started_at = None

    def _runtime_elapsed_sec(self, now=None) -> float:
        """지금까지의 러닝타임(초) — 실전 모드 + 감시 중일 때만 계속 흐른다 (v2.4)."""
        if now is None:
            now = time.monotonic()
        try:
            now = float(now)
        except (TypeError, ValueError):
            now = time.monotonic()
        elapsed = float(getattr(self, "_run_elapsed_accum", 0.0) or 0.0)
        start = getattr(self, "_run_started_at", None)
        if start is not None and self.running and not self.dry_run:
            elapsed += max(0.0, now - float(start))
        return max(0.0, elapsed)

    def _runtime_text(self, now=None) -> str:
        """배지 옆 러닝타임 — 누적 시간을 항상 '(1H 36M)' 형식으로 보여 준다 (v2.4)."""
        return format_runtime(self._runtime_elapsed_sec(now))

    def _update_runtime_label(self, now=None) -> None:
        lbl = getattr(self, "runtime_lbl", None)
        if lbl is None:
            return
        try:
            lbl.configure(text=self._runtime_text(now))
        except Exception:
            pass

    def _runtime_tick(self) -> None:
        """15초마다 러닝타임 라벨을 갱신하고 다음 예약을 건다 (앱 종료 시 취소)."""
        self._runtime_job = None
        if self._quitting:
            return
        self._update_runtime_label()
        try:
            self._runtime_job = self.root.after(RUNTIME_TICK_MS, self._runtime_tick)
        except Exception:
            self._runtime_job = None

    def _update_main_button(self) -> None:
        pal = self.pal
        btn = getattr(self, "main_btn", None)
        if btn is None:
            return
        if getattr(self, "remote_blocked", False):
            # v2.5.0: 원격 종료 스위치(enabled=false) — 시작 버튼을 누를 수 없다
            btn.configure(text=STATUS_BLOCKED_BUTTON_TEXT, state="disabled",
                          bg=pal["secondary"], fg=pal["text_dim"],
                          disabledforeground=self._disabled_fg(btn, pal["secondary"]))
            return
        if self.capture_proc is not None:
            btn.configure(text="사진 캡처 중 · 감시 멈춤", state="disabled",
                          bg=pal["secondary"], fg=pal["text_dim"],
                          disabledforeground=self._disabled_fg(btn, pal["secondary"]))
            return
        if not self.running:
            btn.configure(text="▶ 감시 시작", state="normal", bg=pal["secondary"],
                          fg=pal["secondary_fg"], activebackground=pal["secondary_hover"],
                          activeforeground=pal["text"])
        elif self.dry_run:
            btn.configure(text="일시정지", state="normal", bg=pal["amber"], fg=pal["amber_text"],
                          activebackground=pal["amber_hover"], activeforeground=pal["amber_text"])
        else:
            btn.configure(text="일시정지", state="normal", bg=pal["emerald"],
                          fg=pal["emerald_text"], activebackground=pal["emerald_hover"],
                          activeforeground=pal["emerald_text"])
        if self.ui_locked:
            # 화면 잠금 중에는 시작/일시정지 버튼을 누를 수 없다 (F9 단축키는 동작)
            # v2.4.2: 진한 색 버튼 위에서도 글씨가 또렷하게 보이는 색을 고른다
            btn.configure(state="disabled", disabledforeground=self._disabled_fg(btn))

    def _update_count(self) -> None:
        lbl = getattr(self, "count_lbl", None)
        if lbl is not None:
            lbl.configure(text=str(self.counter.count))
        # v2.2: 위젯의 오늘 N건 · 앱별 건수도 같이 맞춘다
        try:
            self._sync_widget()
        except Exception:
            pass

    # ----- 최근 기록 (창 높이에 따라 늘고 주는 Text) -----
    def _log_at_bottom(self) -> bool:
        """최근 기록이 맨 아래(최신)를 보고 있는지. 사용자가 위로 올려 읽는 중이면 False."""
        widget = getattr(self, "log_text", None)
        if widget is None:
            return True
        try:
            view = widget.yview()
        except Exception:
            return True
        if not view:
            return True
        try:
            return float(view[1]) >= 0.999
        except (TypeError, ValueError, IndexError):
            return True

    def _render_logs(self) -> None:
        """최근 기록을 다시 그린다.

        v2.3: 새 기록이 들어오면 스크롤 위치와 상관없이 **항상 맨 아래(최신)**로 내려준다.
        (예전에는 위로 올려 읽는 중에는 따라가지 않았는데, 새 접수가 들어와도 예전 자리에
        머물러 있어서 새 기록을 놓쳤기 때문)
        """
        pal = self.pal
        entries = list(self.log_lines)
        widget = getattr(self, "log_text", None)
        if widget is None:
            return
        try:
            widget.configure(state="normal")
            widget.delete("1.0", "end")
            for text, level in entries:
                widget.insert("end", text + "\n", level)
            widget.configure(state="disabled")
        except Exception:
            return
        self._following_log = True
        # v2.4: 새 기록 뒤에는 항상 맨 밑(정수 줄 경계)에 맞춘다
        # v2.4.1: see("end") + yview_moveto(1.0) 를 한 곳(_scroll_log_to_bottom)에서
        self._scroll_log_to_bottom()

    def add_log(self, level: str, text: str, show: bool = True) -> None:
        """최근 기록에 한 줄 추가.

        v2.3 — 최근 기록 화면에는 “주문과 관련된 것”만 보입니다.
          · show=True  (화면에 표시) : 접수 성공 · 테스트 모드 감지 · 감시 시작/일시정지 ·
            긴급 중단 · 오류/경고(사진 없음·클릭 실패·업데이트 실패 등) · 오늘 접수 건수 초기화 ·
            버튼 사진 갱신
          · show=False (화면에 숨김) : 설정 펼침/접힘 · UI 배율 · 화면 잠금/해제 · 테마 변경 ·
            위젯 모드 전환/메인 창 복귀 · 항상 위 토글 같은 사소한 UI 조작 기록
            → self.hidden_log_lines 에만 남고 최근 기록에는 절대 그리지 않습니다.
        """
        stamp = time.strftime("%H:%M:%S")
        if level not in ("accept", "test", "error", "info"):
            level = "info"
        line = f"{stamp} · {text}"
        if not show:
            self.hidden_log_lines.append((line, level))
            return
        self.log_lines.append((line, level))
        self._render_logs()

    def _show_message(self, title: str, text: str, kind: str = "error") -> None:
        """안내 팝업.

        kind="info" → 파란 i 안내 아이콘(showinfo) · 그 밖(기본 "error") → 빨간 X(showerror).
        v2.5.1: "현재 최신 버전입니다" 처럼 정상 안내인데도 showerror(빨간 X)로 떠서 오류인 줄
        알게 하던 것을 바로잡았다. 진짜 오류·실패일 때만 showerror 를 쓴다.
        """
        try:
            from tkinter import messagebox
            body = f"{title}\n\n{text}"
            if kind == "info":
                messagebox.showinfo(APP_NAME, body, parent=self.root)
            else:
                messagebox.showerror(APP_NAME, body, parent=self.root)
        except Exception:
            pass

    def _ask_yes_no(self, title: str, text: str) -> bool:
        try:
            from tkinter import messagebox
            return bool(messagebox.askyesno(APP_NAME, text, parent=self.root))
        except Exception:
            return False

    # ----- 엔진 이벤트 (엔진 스레드 → 큐 → Tk 메인 스레드) -----
    def _on_engine_event(self, kind: str, **data) -> None:
        self.ui_queue.put((kind, data))

    def _poll(self) -> None:
        if self._quitting:
            return
        try:
            while True:
                kind, data = self.ui_queue.get_nowait()
                self._handle_event(kind, data)
        except queue.Empty:
            pass
        if self.counter.ensure_today() or self.app_counts.ensure_today():
            self._update_count()
            self.add_log("info", "날짜 변경 — 오늘 접수 0으로 초기화")
        self._update_window_rect()
        # v2.4: 5분 미사용 자동 잠금 (Windows 전용 — 비Windows·실패 시 조용히 패스)
        try:
            self._maybe_check_idle_auto_lock()
        except Exception:
            pass
        self.root.after(120, self._poll)

    def _handle_event(self, kind: str, data: dict) -> None:
        if kind == "accept":
            label = data.get("label", "")
            score = float(data.get("score", 0.0))
            # v2.2: 앱별 오늘 건수 (위젯 맨 아래 배0 쿠0 요0 땡0) — 실전 접수만 들어온다
            app_key = data.get("app_key") or APP_KEY_BY_LABEL.get(label)
            if app_key:
                self.app_counts.add(app_key, 1)
            self.add_log("accept", f"{label} · 접수 ({score:.2f})")
            self._update_count()
            if data.get("restore_error"):
                self.add_log("error", f"{label} · 원위치 복귀 실패")
        elif kind == "pending":
            label = data.get("label", "")
            delay = float(data.get("delay", 0.0))
            self.add_log("test", f"{label} · 감지 — {delay:.1f}초 뒤 확인")
        elif kind == "cancelled":
            label = data.get("label", "")
            self.add_log("info", f"{label} · 사라짐 — 클릭 안 함")
        elif kind == "detect":
            label = data.get("label", "")
            score = float(data.get("score", 0.0))
            self.add_log("test", f"{label} · 감지 ({score:.2f}) · 테스트")
        elif kind == "click_fail":
            self.add_log("error", f"{data.get('label', '')} · 클릭 실패")
        elif kind == "failsafe":
            self.running = False
            self._pause_runtime_timing()
            if self.ui_locked and self._lock_auto:
                self.set_ui_locked(False, announce=False)  # 긴급 중단 → 자동 잠금도 풀림
            self.add_log("error", "긴급 중단 — 마우스를 왼쪽 위로")
            self._update_badge()
            self._update_main_button()
        elif kind == "notice":
            level = data.get("level", "info")
            text = str(data.get("text", ""))
            if text:
                self.add_log(level if level in ("info", "error", "test") else "info", text)
        elif kind == "hotkey":
            key = data.get("key")
            if key == "f9":
                self.toggle_running()
            elif key == "f10":
                # v2.3.1: F10 은 비상 종료 단축키 — 창 닫기(X)와 달리 묻지 않고 바로 quit()
                self.quit()
        elif kind == "shortcut_state":
            ok = bool(data.get("ok"))
            if ok:
                self.shortcut_state = {"desktop": bool(data.get("desktop")),
                                       "startup": bool(data.get("startup"))}
                if getattr(self, "desktop_switch", None) is not None:
                    self.desktop_switch.set(self.shortcut_state["desktop"])
                    self.startup_switch.set(self.shortcut_state["startup"])
            elif data.get("error"):
                self.add_log("error", "바로가기 상태 확인 실패 — PowerShell 확인 필요")
        elif kind == "shortcut_result":
            self._apply_shortcut_result(data)
        elif kind == "update_checked":
            self._handle_update_checked(data)
        elif kind == "update_applied":
            self._handle_update_applied(data)
        elif kind == "installer_update":
            self._handle_installer_ready(data)
        elif kind == "status_checked":
            self._handle_status_checked(data)

    # ----- 단축키 -----
    def _register_hotkeys(self) -> None:
        kb = getattr(self.core, "keyboard", None)
        if kb is None:
            self.add_log("info", "단축키 사용 불가 — 창 버튼 사용", show=False)
            return
        try:
            kb.add_hotkey("f9", lambda: self.ui_queue.put(("hotkey", {"key": "f9"})))
            kb.add_hotkey("f10", lambda: self.ui_queue.put(("hotkey", {"key": "f10"})))
            self._hotkeys_ok = True
        except Exception:
            self.add_log("info", "단축키 등록 실패 — 창 버튼 사용", show=False)

    def _unhook_hotkeys(self) -> None:
        if not self._hotkeys_ok:
            return
        try:
            self.core.keyboard.unhook_all_hotkeys()
        except Exception:
            pass

    # ----- 화면 잠금 (감시 중 오조작 방지) -----
    def _lockable_buttons(self) -> list:
        """잠금 중에 누를 수 없게 막을 버튼 목록.

        v2.3: 테마 버튼도 설정 안으로 들어와 잠금 대상이 됩니다.
        v2.4: 원터치 프리셋 버튼 · 모드 버튼(설정 안)도 잠금 대상입니다.
        잠금 중에 계속 누를 수 있는 것은 2줄 버튼 바의 [위젯]·[🔒 잠금 해제] 뿐입니다.
        """
        buttons = []
        for name in ("main_btn", "test_btn", "live_btn", "reset_btn", "refresh_btn",
                     "capture_btn", "guide_btn", "settings_btn", "update_btn",
                     "theme_dark_btn", "theme_light_btn"):
            widget = getattr(self, name, None)
            if widget is not None:
                buttons.append(widget)
        try:
            buttons.extend((getattr(self, "preset_buttons", {}) or {}).values())
        except Exception:
            pass
        return buttons

    def _lockable_switches(self) -> list:
        switches = list(getattr(self, "app_switches", {}).values())
        for name in ("pin_switch", "desktop_switch", "startup_switch",
                     "minimize_to_widget_switch"):
            widget = getattr(self, name, None)
            if widget is not None:
                switches.append(widget)
        return switches

    def _lockable_sliders(self) -> list:
        sliders = []
        widget = getattr(self, "ui_scale_slider", None)
        if widget is not None:
            sliders.append(widget)
        sliders.extend(getattr(self, "common_sliders", {}).values())
        sliders.extend(getattr(self, "app_conf_sliders", {}).values())
        return sliders

    def _disabled_fg(self, widget, bg=None) -> str:
        """잠금 중 비활성 버튼 글씨 색 — 그 버튼의 지금 배경색에 맞춰 또렷한 색을 고른다 (v2.4.2).

        진한 색 버튼(일시정지 초록 · 바쁜 매장 주황 · 기본 권장 골드 · 안정형 보라) 위에는
        밝은 흰/연아이보리, 흰/연회색 표면 위에는 진한 회색.
        """
        pal = self.pal
        color = bg
        if color is None and widget is not None:
            try:
                color = widget.kw.get("bg")
            except Exception:
                color = None
            if color is None:
                try:
                    color = widget.cget("bg")
                except Exception:
                    color = None
        try:
            return disabled_text_color(color, pal)
        except Exception:
            return pal.get("text_faint", "#52504C")

    def _apply_lock_state(self) -> None:
        """지금 ui_locked 상태를 버튼·스위치·슬라이더·잠금 버튼·안내 문구에 반영한다."""
        pal = self.pal
        locked = bool(self.ui_locked)
        for btn in self._lockable_buttons():
            try:
                if locked:
                    # v2.4.2: 버튼 배경에 맞춰 또렷한 비활성 글씨색을 고른다
                    btn.configure(state="disabled", disabledforeground=self._disabled_fg(btn))
                else:
                    btn.configure(state="normal")
            except Exception:
                pass
        for switch in self._lockable_switches():
            try:
                switch.set_locked(locked)
            except Exception:
                pass
        for slider in self._lockable_sliders():
            try:
                slider.set_locked(locked)
            except Exception:
                pass
        lock_btn = getattr(self, "lock_btn", None)
        if lock_btn is not None:
            try:
                lock_btn.configure(
                    text="🔒 잠금 해제" if locked else "🔓 잠금",
                    state="normal",  # 잠금 중에도 항상 클릭 가능
                    bg=pal["amber"] if locked else pal["secondary"],
                    fg=pal["amber_text"] if locked else pal["text"],
                    activebackground=pal["amber_hover"] if locked else pal["secondary_hover"],
                    activeforeground=pal["amber_text"] if locked else pal["text"],
                )
            except Exception:
                pass
        # v2.4.1: 잠금 중에도 [위젯(최소화)] 는 비활성화하지 않는다 — 누르면 위젯 모드로
        # 바로 들어가고 잠금 상태는 그대로 유지된다. (잠금 중 클릭 가능: ▲/▼ · 위젯(최소화) · 잠금 해제)
        widget_btn = getattr(self, "widget_btn", None)
        if widget_btn is not None:
            try:
                widget_btn.configure(state="normal")
            except Exception:
                pass
        lbl = getattr(self, "lock_status_lbl", None)
        if lbl is not None:
            try:
                try:
                    manager = lbl.winfo_manager()
                except Exception:
                    manager = None
                packed = (manager == "pack") if isinstance(manager, str) else bool(getattr(lbl, "pack_kw", None))
                if locked:
                    lbl.configure(text="🔒 화면 잠금됨 (오조작 방지)  —  풀려면 위의 [🔒 잠금 해제]")
                    if not packed:
                        lbl.pack(fill="x", pady=(self.px(5), 0))
                else:
                    lbl.configure(text="")
                    if packed:
                        lbl.pack_forget()
            except Exception:
                pass
        if not locked:
            self._update_main_button()
        # v2.2: 위젯에도 잠금 표시를 맞춘다
        try:
            self._sync_widget()
        except Exception:
            pass
        # v2.3.1: 최근 기록 ▲/▼ 버튼도 잠금 상태·화면 한도를 함께 따른다
        try:
            self._update_log_line_controls()
        except Exception:
            pass

    def set_ui_locked(self, locked: bool, auto: bool = False, announce: bool = True) -> None:
        """화면 잠금을 켜고 끈다. auto=True 면 감시 시작으로 자동 활성화된 잠금.

        v2.3.2: 잠금이 걸릴 때 [설정] 이 펼쳐져 있으면 자동으로 [설정 접기] 로 접고
        창을 접힌 크기로 줄인다 (수동 [🔓 잠금]·감시 시작 자동 잠금 둘 다).
        """
        locked = bool(locked)
        if locked == self.ui_locked:
            return
        self.ui_locked = locked
        self._lock_auto = bool(auto) if locked else False
        collapsed = False
        if locked and self.settings_open:
            # 잠금이 되면 설정 창도 자동으로 설정 접기 모드로 — 화면을 깔끔하게
            self.settings_open = False
            update_state({"settings_open": False}, self.state_path)
            collapsed = True
        if collapsed:
            # 설정 카드를 없애고 잠금 상태(퀵 바·버튼 비활성·잠금 안내줄)까지 한 번에 다시 그린다
            self._refresh_ui()
            try:
                self._apply_target_window_size()   # 접힌 크기로 — 오른쪽 기준이면 오른쪽 끝 고정
            except Exception:
                pass
            try:
                self._update_log_line_controls()
            except Exception:
                pass
        else:
            self._apply_lock_state()
        try:
            self._apply_panel_heights()  # 잠금 안내 줄이 생기거나 사라지면 높이 배분 갱신
        except Exception:
            pass
        if announce:
            if locked:
                self.add_log("info", "🔒 화면 잠금됨 (오조작 방지)" + (" · 자동" if auto else ""), show=False)
            else:
                self.add_log("info", "🔓 화면 잠금 해제됨", show=False)

    def toggle_lock(self) -> None:
        """2줄 버튼 바의 [🔓 잠금] / [🔒 잠금 해제] 버튼 — 잠금 중에도 항상 클릭할 수 있다."""
        if self.ui_locked:
            self.set_ui_locked(False)
        else:
            self.set_ui_locked(True, auto=False)

    # ----- v2.4: 5분 미사용 자동 잠금 (Windows GetLastInputInfo) -----
    def _idle_input_age_sec(self):
        """마지막 사람 입력 후 경과 초. 비Windows/실패 시 None."""
        return last_input_idle_sec()

    def _last_auto_click_monotonic(self):
        try:
            value = getattr(self.engine, "last_auto_click_at", None)
            return None if value is None else float(value)
        except (TypeError, ValueError):
            return None

    def _check_idle_auto_lock(self, now=None, idle_sec=None) -> bool:
        """5분 이상 사람 입력이 없으면 자동으로 잠근다 (v2.4).

        · 위젯 모드 여부와 무관하게 동작, 잠김과 동시에 설정은 자동으로 접힌다(set_ui_locked).
        · 우리 프로그램의 자동 클릭(engine.last_auto_click_at)은 사람 움직임으로 치지 않는다:
          OS 의 마지막 입력 시각이 우리 자동 클릭 시각과 (오차 2초 이내로) 같으면 사람 입력이
          아니라고 보고 _last_human_activity_at 을 갱신하지 않는다.
        반환: 이번 확인에서 새로 잠갔으면 True.
        """
        if getattr(self, "_quitting", False):
            return False
        if now is None:
            now = time.monotonic()
        try:
            now = float(now)
        except (TypeError, ValueError):
            now = time.monotonic()
        if idle_sec is None:
            idle_sec = self._idle_input_age_sec()
        if idle_sec is None:
            return False
        try:
            idle_sec = max(0.0, float(idle_sec))
        except (TypeError, ValueError):
            return False
        last_auto = self._last_auto_click_monotonic()
        from_auto = False
        if last_auto is not None:
            try:
                from_auto = abs(max(0.0, now - last_auto) - idle_sec) <= AUTO_CLICK_IDLE_TOLERANCE_SEC
            except Exception:
                from_auto = False
        if not from_auto and idle_sec < AUTO_LOCK_IDLE_SEC:
            # 사람이 최근에 입력했다 — 마지막 사람 입력 시각을 갱신
            self._last_human_activity_at = now - idle_sec
        if getattr(self, "_last_human_activity_at", None) is None:
            self._last_human_activity_at = now - idle_sec
        idle_for = max(0.0, now - float(self._last_human_activity_at))
        if idle_for >= AUTO_LOCK_IDLE_SEC and not self.ui_locked:
            try:
                self.set_ui_locked(True, auto=True, announce=False)
            except Exception:
                return False
            self.add_log("info", "🔒 화면 잠금됨 (5분 미사용 · 자동)", show=False)
            return True
        return False

    def _maybe_check_idle_auto_lock(self) -> None:
        """_poll 에서 1초 간격으로만 5분 미사용 자동 잠금을 확인한다."""
        now = time.monotonic()
        if now - float(getattr(self, "_last_idle_check_at", 0.0) or 0.0) < AUTO_LOCK_IDLE_CHECK_SEC:
            return
        self._last_idle_check_at = now
        self._check_idle_auto_lock(now)

    def set_minimize_to_widget(self, enabled: bool) -> None:
        """편의 기능 (v2.2) — 메인 창을 최소화(—)했을 때 미니 위젯으로 바꿀지 (gui_state.json 저장)."""
        if self.ui_locked:
            return
        self.minimize_to_widget = bool(enabled)
        update_state({"minimize_to_widget": self.minimize_to_widget}, self.state_path)
        self.add_log("info", f"최소화하면 미니 위젯으로 {'켜짐' if self.minimize_to_widget else '꺼짐'}", show=False)

    # (v2.5.4: set_start_in_widget_mode · set_restore_mouse 는 없앴다 — 항상 끔 / 항상 켬 고정)

    # ----- 바탕화면 미니 위젯 (v2.2) -----
    def _widget_window_alive(self) -> bool:
        """지금 self.widget 창(Toplevel)이 실제로 살아 있는지 (v2.4.2 · winfo_exists 확인)."""
        widget = getattr(self, "widget", None)
        if widget is None:
            return False
        checker = getattr(widget, "is_alive", None)
        if callable(checker):
            try:
                return bool(checker())
            except Exception:
                return False
        win = getattr(widget, "win", None)
        if win is None:
            return False
        try:
            return bool(win.winfo_exists())
        except Exception:
            return False

    def _drop_widget(self, _reason: str = "") -> None:
        """죽은(파괴된) 위젯 참조를 버린다 — 다음 [위젯(최소화)] 때 _ensure_widget() 이 새로 만든다 (v2.4.2)."""
        widget = getattr(self, "widget", None)
        if widget is not None:
            try:
                widget.destroy()
            except Exception:
                pass
        self.widget = None
        self._widget_icon_photo = None

    def _ensure_widget(self):
        """위젯은 처음 필요할 때 한 번만 만든다 (메인 창을 열기만 할 때는 안 만듬).

        v2.4.2: self.widget.win 이 아직 살아 있는지(winfo_exists) 매번 확인하고,
        파괴됐으면 버리고 새로 만든다 — 죽은 Toplevel 을 보여 주려다 [위젯(최소화)] 가
        먹통이 되지 않게.
        """
        if self.widget is not None:
            if self._widget_window_alive():
                return self.widget
            self._drop_widget("dead")
        self.widget = FloatingWidget(
            self.root, pal=WIDGET_PALETTE, font_family=self.font_family,
            scale=self.scale, on_click=self.restore_main_window,
            on_move=self._on_widget_moved, screen_size=self._screen_size,
        )
        if getattr(self.widget, "win", None) is None:
            self.widget = None
            self.add_log("error", "미니 위젯 창을 만들지 못했습니다")
            return None
        self._apply_widget_icon()
        self._sync_widget()
        return self.widget

    def _apply_widget_icon(self) -> None:
        """위젯 Toplevel 도 메인 창과 같은 아이콘 — 참조를 인스턴스에 보관한다 (GC 방지)."""
        widget = self.widget
        win = getattr(widget, "win", None) if widget is not None else None
        self._widget_icon_photo = None
        if win is None:
            return
        try:
            # 메인 창에서 이미 만든 PhotoImage 가 있으면 그대로 같이 쓴다
            if self._icon_photo is not None:
                try:
                    win.iconphoto(True, self._icon_photo)
                except Exception:
                    pass
                self._widget_icon_photo = self._icon_photo
                if os.name == "nt" and self.icon_ico.is_file():
                    bmp = prepare_ascii_icon_path(self.icon_ico)
                    try:
                        win.iconbitmap(default=str(bmp))
                    except Exception:
                        pass
                return
            self._widget_icon_photo = apply_icon_to_window(win, self.icon_ico, self.icon_png)
        except Exception:
            self._widget_icon_photo = None

    def _sync_widget(self) -> None:
        """지금 상태(상태등·오늘 건수·앱별 건수·잠금)를 위젯에 반영한다. 위젯이 없으면 아무 일도 안 한다."""
        widget = getattr(self, "widget", None)
        if widget is None or not self._widget_window_alive():
            return
        if self.capture_proc is not None or not self.running:
            status = "paused"
        elif self.dry_run:
            status = "test"
        else:
            status = "live"
        widget.update_state(
            status=status, count=self.counter.count,
            app_counts=self.app_counts.snapshot(), locked=self.ui_locked,
        )

    def _widget_start_pos(self, widget) -> tuple:
        """위젯을 띄울 위치 — 저장된 마지막 위치(widget_x, widget_y), 없으면 왼쪽 아래 작업표시줄 위(v2.5.3)."""
        sw, sh = self._screen_size()
        saved = self.saved_widget_pos or {}
        if all(k in saved for k in ("x", "y")):
            return clamp_widget_pos(saved["x"], saved["y"], widget.w, widget.h, sw, sh)
        return default_widget_pos(widget.w, widget.h, sw, sh)

    def _on_widget_moved(self, x, y) -> None:
        """위젯을 끌어 놓은 위치를 gui_state.json 에 저장한다."""
        self.saved_widget_pos = {"x": int(x), "y": int(y)}
        update_state({"widget_x": int(x), "widget_y": int(y)}, self.state_path)
        if self.widget_mode:
            try:
                self._update_window_rect()  # 옮긴 자리로 캡처 제외 영역도 바로 갱신
            except Exception:
                pass

    def enter_widget_mode(self, announce: bool = True) -> None:
        """메인 창을 숨기고(withdraw) 바탕화면 미니 위젯만 띄운다 (v2.2).

        감시·자동클릭·F9/F10/(0,0) FAILSAFE 는 그대로 돌아간다.
        v2.4.2: self.widget_mode 가 True 인데 위젯 창이 파괴·숨김 상태인 '먹통' 상태를
        자동 복구하고, 표시에 실패하면 조용히 삼키지 않고 메인 창을 되돌린 뒤 로그를 남긴다.
        """
        if self.widget_mode:
            # 위젯이 진짜로 살아 있고 보이고 있을 때만 '이미 위젯 모드'로 본다
            widget = getattr(self, "widget", None)
            alive = self._widget_window_alive()
            visible = bool(getattr(widget, "_visible", False)) if widget is not None else False
            if alive and visible:
                return
            # v2.4.2: 상태가 어긋났다 → 자동 복구하고 아래에서 새로 연다
            self.widget_mode = False
            self.add_log("error", "위젯 상태 복구 — 위젯 모드 다시 열기", show=False)
        widget = self._ensure_widget()
        if widget is None or getattr(widget, "win", None) is None:
            self.add_log("error", "미니 위젯 창 없음 — 위젯 모드로 전환하지 못했습니다")
            return
        try:
            self._save_geometry()  # 메인 창 위치는 그대로 기억
        except Exception as exc:
            self.add_log("error", f"창 위치 저장 실패 — {exc}", show=False)
        self.widget_mode = True
        self._unmap_guard = True
        try:
            self.root.withdraw()
        except Exception as exc:
            self.add_log("error", f"메인 창 숨김 실패 — {exc}", show=False)
        finally:
            self._unmap_guard = False
        try:
            x, y = self._widget_start_pos(widget)
            shown = bool(widget.show(x, y))
        except Exception as exc:
            shown = False
            self.add_log("error", f"미니 위젯 표시 실패 — {exc}", show=False)
        if not shown or not self._widget_window_alive():
            # v2.4.2: 위젯이 안 떴으면 메인 창을 되돌리고 상태를 원복 (창이 사라져 먹통 되는 일 방지)
            self.widget_mode = False
            try:
                self.root.deiconify()
                self.root.lift()
            except Exception:
                pass
            self._drop_widget("show-failed")
            self.add_log("error", "미니 위젯 표시 실패 — 메인 창으로 되돌림", show=True)
            try:
                self._update_window_rect()
            except Exception:
                pass
            return
        try:
            self._sync_widget()
            self._update_window_rect()  # 캡처 제외: 이제 위젯 영역만
        except Exception:
            pass
        # v2.4: [위젯(최소화)] 로 위젯 모드에 들어가면 자동으로 화면을 잠근다
        # (메인 창으로 돌아왔을 때 실수로 일시정지·설정을 누르는 일 방지)
        if not self.ui_locked:
            try:
                self.set_ui_locked(True, auto=True, announce=False)
            except Exception:
                pass
        if announce:
            self.add_log("info", "미니 위젯 모드 — 위젯을 클릭하면 메인 창으로 돌아옵니다", show=False)

    def restore_main_window(self) -> None:
        """위젯을 숨기고 메인 창을 다시 띄운다 (위젯 클릭·더블클릭)."""
        if not self.widget_mode:
            return
        widget = getattr(self, "widget", None)
        if widget is not None:
            try:
                widget.hide()
            except Exception:
                pass
            if not self._widget_window_alive():
                self._drop_widget("restore")  # v2.4.2: 죽은 위젯은 버린다
        self.widget_mode = False
        self._unmap_guard = True
        try:
            self.root.deiconify()
            self.root.lift()
            if self.always_on_top:
                try:
                    self.root.attributes("-topmost", True)
                except Exception:
                    pass
        except Exception:
            pass
        finally:
            self._unmap_guard = False
        try:
            self._update_window_rect()  # 캡처 제외: 다시 메인 창 영역
        except Exception:
            pass
        self.add_log("info", "메인 창으로 복귀", show=False)

    def _on_root_unmap(self, event=None) -> None:
        """메인 창을 최소화(—)하면 미니 위젯 모드로 전환한다 (편의 옵션 기본 ON)."""
        widget = getattr(event, "widget", None)
        if widget is not None and widget is not self.root:
            return
        if self._unmap_guard or self.widget_mode or not self.minimize_to_widget:
            return
        try:
            state = str(self.root.state())
        except Exception:
            return
        if state == "iconic":
            self.enter_widget_mode()

    # ----- 버튼 동작 -----
    def set_running(self, running: bool, announce: bool = True) -> None:
        if self.capture_proc is not None:
            return
        if running and getattr(self, "remote_blocked", False):
            # v2.5.0: 원격 스위치(enabled=false)로 공식 배포가 중단되면 감시를 시작할 수 없다
            try:
                self._update_main_button()
            except Exception:
                pass
            return
        was_running = self.running
        self.running = bool(running)
        self.engine.set_paused(not self.running)
        # v2.4: 러닝타임은 실전 모드 + 감시 중일 때만 흐른다.
        #  일시정지하면 누적해 두고 멈춘 시간 그대로 표시, 다시 실전 감시를 재개하면 이어서 흐른다.
        if self.running and not was_running:
            if not self.dry_run:
                self._start_runtime_timing()
        elif not self.running:
            self._pause_runtime_timing()
        # 일시정지하면 자동 잠금은 풀린다 (직접 잠근 경우는 유지)
        if not self.running and self.ui_locked and self._lock_auto:
            self.set_ui_locked(False, announce=False)
        if announce:
            self.add_log("info", "감시 시작" if self.running else "일시정지")
        # 감시 시작(실행 중 상태 진입) → 자동 화면 잠금
        if self.running and not was_running and self.auto_lock_on_run and not self.ui_locked:
            self.set_ui_locked(True, auto=True)
        self._update_badge()
        self._update_main_button()

    def toggle_running(self) -> None:
        if self.capture_proc is not None:
            return
        if not self.running and getattr(self, "remote_blocked", False):
            return  # v2.5.0: 원격 종료 스위치 상태에서는 재시작 불가
        self.set_running(not self.running)

    def set_mode(self, dry_run: bool) -> None:
        if self.ui_locked:
            return
        dry_run = bool(dry_run)
        if dry_run == self.dry_run:
            return
        try:
            patch_config({"dry_run": dry_run}, self.config_path)
        except ConfigSaveError as exc:
            self._show_message("저장 실패", "config.json 을 저장하지 못했습니다.\n" + str(exc))
            return
        self.engine.reload()
        self._sync_from_engine()
        # v2.4: 테스트 모드로 가면 러닝타임을 멈추고 누적, 실전 모드(감시 중이면)로 가면 이어서 흐른다
        if self.dry_run:
            self._pause_runtime_timing()
        elif self.running:
            self._start_runtime_timing()
        self._style_mode_buttons()
        self._apply_preset_styles()
        self._update_badge()
        self._update_main_button()
        if dry_run:
            self.add_log("test", "테스트 모드 — 감지만 함")
        else:
            self.add_log("info", "실전 모드 — 실제 클릭")

    def set_app_enabled(self, key: str, enabled: bool) -> None:
        if self.ui_locked:
            return
        enabled = bool(enabled)
        try:
            patch_config({"apps": {key: {"enabled": enabled}}}, self.config_path)
        except ConfigSaveError as exc:
            switch = self.app_switches.get(key)
            if switch is not None:
                switch.set(not enabled)
            self._show_message("저장 실패", "config.json 을 저장하지 못했습니다.\n" + str(exc))
            return
        self.engine.reload()
        self._sync_from_engine()
        self._render_app_counts()
        self.add_log("info", f"{APP_LABELS.get(key, key)} {'켜짐' if enabled else '꺼짐'}", show=False)

    def set_topmost(self, enabled: bool) -> None:
        if self.ui_locked:
            return
        self.always_on_top = bool(enabled)
        update_state({"always_on_top": self.always_on_top}, self.state_path)
        self._apply_topmost()
        # v2.4: 항상 위가 켜졌을 때만 메인 창 영역을 감시 제외로 마스킹하므로 지금 바로 갱신
        try:
            self._update_window_rect()
        except Exception:
            pass
        self.add_log("info", f"항상 위 고정 {'켜짐' if self.always_on_top else '꺼짐'}", show=False)

    # ----- 원터치 프리셋 3종 (v2.4 · v2.4.1 기억·색 구분) -----
    def _preset_matches(self, preset) -> bool:
        """지금 설정(공통 시간 + 프리셋이 지정한 일치율)이 이 프리셋과 같은지.

        세 프리셋 모두 대기·주기·쿨타임 시간과 4개 앱 confidence 까지 본다
        (2027-01-01: 바쁜 매장 0.80 · 기본 권장 0.85 · 안정형 0.90).
        """
        cs = getattr(self, "common_settings", {}) or {}
        try:
            if abs(float(cs.get("initial_click_delay_sec", -999)) - float(preset["delay"])) > 0.01:
                return False
            if abs(float(cs.get("scan_interval_sec", -999)) - float(preset["scan"])) > 0.01:
                return False
            if abs(float(cs.get("cooldown_sec", -999)) - float(preset["cooldown"])) > 0.01:
                return False
        except (TypeError, ValueError):
            return False
        conf = preset.get("confidence")
        if conf is not None:
            app_conf = getattr(self, "app_conf", {}) or {}
            for key, _label in APP_DEFS:
                try:
                    if abs(float(app_conf.get(key, -999)) - float(conf)) > 0.005:
                        return False
                except (TypeError, ValueError):
                    return False
        return True

    def active_preset_key(self):
        """지금 버튼 불이 켜져야 할 프리셋 키 (v2.4.1 · 없으면 None → 3개 불 모두 OFF).

        · 지금 config.json 값이 어떤 프리셋과 일치할 때만 그 버튼을 켠다.
        · 마지막으로 누른 프리셋(last_preset)이 기억돼 있고 설정이 그대로면 그것을 우선한다.
        · 슬라이더를 사람이 직접 움직인 상태(_preset_manual)면, 설정값이 우연히 프리셋과
          같아 보여도 불을 켜지 않는다 (사용자가 직접 정한 커스텀 설정).
        """
        last = getattr(self, "last_preset", None)
        if last in PRESET_BY_KEY:
            try:
                if self._preset_matches(PRESET_BY_KEY[last]):
                    return last
            except Exception:
                pass
        if getattr(self, "_preset_manual", False):
            return None
        for preset in PRESETS:
            try:
                if self._preset_matches(preset):
                    return preset["key"]
            except Exception:
                continue
        return None

    def _apply_preset_styles(self) -> None:
        """활성 프리셋 버튼은 프리셋별 고유 색, 나머지는 차분한 기본 표면색 (v2.4.1).

        · 🔥 바쁜 매장 = 주황 #EA580C (hover #C2410C · 흰 글씨)
        · ⚖️ 기본 권장 = 골드 #D97706 (hover #B45309 · 흰 글씨)
        · 🛡️ 안정형 = 보라 #7C3AED (hover #6D28D9 · 흰 글씨)
        (초록색 일시정지/감시 시작 버튼과 확 구분 · 파란색 미사용)
        """
        pal = self.pal
        active = self.active_preset_key()
        for key, btn in (getattr(self, "preset_buttons", {}) or {}).items():
            colors = PRESET_ACTIVE_COLORS.get(key) or {}
            try:
                if key == active and colors:
                    btn.configure(bg=colors["bg"], fg=colors["fg"],
                                  activebackground=colors["hover"],
                                  activeforeground=colors["fg"])
                else:
                    btn.configure(bg=pal["secondary"], fg=pal["text"],
                                  activebackground=pal["secondary_hover"], activeforeground=pal["text"])
            except Exception:
                pass

    def _apply_config_values_to_widgets(self) -> None:
        """불러온 설정값을 슬라이더·라벨·모드 버튼·프리셋 강조에 반영한다."""
        try:
            for key, slider in (getattr(self, "common_sliders", {}) or {}).items():
                val = float(self.common_settings.get(key, DEFAULT_COMMON.get(key, 0.0)))
                slider.set(val)
                lbl = (getattr(self, "common_value_labels", {}) or {}).get(key)
                if lbl is not None:
                    lbl.configure(text=f"{val:.1f}초")
            for key, slider in (getattr(self, "app_conf_sliders", {}) or {}).items():
                val = float(self.app_conf.get(key, DEFAULT_COMMON["confidence"]))
                slider.set(val)
                lbl = (getattr(self, "app_conf_labels", {}) or {}).get(key)
                if lbl is not None:
                    lbl.configure(text=f"{val:.2f}")
        except Exception:
            pass
        try:
            self._style_mode_buttons()
        except Exception:
            pass
        self._apply_preset_styles()

    def apply_preset(self, key: str) -> bool:
        """원터치 프리셋을 적용한다 — config.json 에 즉시 저장 + 슬라이더 반영 (v2.4).

        · 🔥 바쁜 매장: 대기 0.5 · 주기 1.0 · 쿨타임 1.0 · 4개 앱 일치율 0.80
        · ⚖️ 기본 권장: 대기 2.5 · 주기 1.5 · 쿨타임 3.0 · 4개 앱 일치율 0.85
        · 🛡️ 안정형: 대기 2.5 · 주기 1.5 · 쿨타임 5.0 · 4개 앱 일치율 0.90
        """
        if self.ui_locked:
            return False
        preset = PRESET_BY_KEY.get(str(key))
        if preset is None:
            return False
        patch = {"defaults": {
            "initial_click_delay_sec": float(preset["delay"]),
            "scan_interval_sec": float(preset["scan"]),
            "cooldown_sec": float(preset["cooldown"]),
        }}
        if preset.get("confidence") is not None:
            patch["apps"] = {k: {"confidence": float(preset["confidence"])}
                             for k, _label in APP_DEFS}
        try:
            patch_config(patch, self.config_path)
        except ConfigSaveError as exc:
            self._show_message("저장 실패", "config.json 을 저장하지 못했습니다.\n" + str(exc))
            return False
        self.engine.reload()
        self._sync_from_engine()
        self._load_config_values()
        # v2.4.1: 마지막으로 누른 프리셋 기억 — 누른 뒤 껐다 켜도 같은 버튼이 켜져 있게
        self.last_preset = str(preset["key"])
        self._preset_manual = False
        update_state({"last_preset": self.last_preset}, self.state_path)
        self._apply_config_values_to_widgets()
        self.add_log("info", f"프리셋 — {preset['label']} 적용", show=False)
        return True

    def _mark_preset_manual(self) -> None:
        """슬라이더를 사람이 직접 움직임 — 프리셋 기억을 해제하고 3개 버튼 불을 끈다 (v2.4.1)."""
        self.last_preset = None
        self._preset_manual = True
        update_state({"last_preset": None}, self.state_path)

    # ----- 슬라이더 (공통 시간 / 앱별 일치율) -----
    def _on_common_slider(self, key: str, value: float, final: bool, label_widget, unit: str) -> None:
        if self.ui_locked:
            return
        value = round(float(value), 2)
        self.common_settings[key] = value
        try:
            label_widget.configure(text=f"{value:.1f}{unit}")
        except Exception:
            pass
        if not final:
            return
        name = next((n for k, n, *_ in COMMON_SLIDERS if k == key), key)
        if self._save_config_patch({"defaults": {key: value}}, f"{name} {value:.1f}{unit}"):
            self._mark_preset_manual()
            self._apply_preset_styles()

    def _on_app_confidence(self, app_key: str, value: float, final: bool, label_widget) -> None:
        if self.ui_locked:
            return
        value = round(float(value), 2)
        self.app_conf[app_key] = value
        try:
            label_widget.configure(text=f"{value:.2f}")
        except Exception:
            pass
        if not final:
            return
        if self._save_config_patch({"apps": {app_key: {"confidence": value}}},
                                   f"{APP_LABELS.get(app_key, app_key)} 일치율 {value:.2f}"):
            self._mark_preset_manual()
            self._apply_preset_styles()

    def _save_config_patch(self, patch: dict, log_text: str) -> bool:
        try:
            patch_config(patch, self.config_path)
        except ConfigSaveError as exc:
            self._show_message("저장 실패", "config.json 을 저장하지 못했습니다.\n" + str(exc))
            return False
        self.engine.reload()
        self._sync_from_engine()
        self.add_log("info", log_text + " 저장", show=False)
        return True

    # ----- 바로가기 (바탕화면 아이콘 / 시작 시 자동 실행) -----
    def _refresh_shortcut_state(self) -> None:
        if not self.shortcut_supported:
            return
        runner = self.ps_runner

        def worker():
            state = get_shortcut_state(runner=runner)
            self.ui_queue.put(("shortcut_state", state))

        threading.Thread(target=worker, name="shortcut-state", daemon=True).start()

    def set_desktop_shortcut(self, enabled: bool) -> None:
        if self.ui_locked:
            return
        self._apply_shortcut_async("desktop", enabled)

    def set_startup_shortcut(self, enabled: bool) -> None:
        if self.ui_locked:
            return
        self._apply_shortcut_async("startup", enabled)

    def _apply_shortcut_async(self, folder: str, enabled: bool) -> None:
        switch = getattr(self, "desktop_switch", None) if folder == "desktop" else getattr(self, "startup_switch", None)
        name = "바탕화면 아이콘" if folder == "desktop" else "시작 시 자동 실행"
        if not self.shortcut_supported:
            if switch is not None:
                switch.set(not enabled)
            self.add_log("error", "바로가기는 Windows에서만 만들 수 있음")
            return
        self.add_log("info", f"{name} {'만드는 중…' if enabled else '지우는 중…'}", show=False)
        if getattr(getattr(self, "paths", None), "frozen", False):
            # v2.5.0: 설치본은 주문자동수락.exe 를 바로 가리키는 바로가기를 만든다
            spec = shortcut_spec(self.app_dir, frozen_exe=sys.executable,
                                 icon_path=getattr(self, "icon_ico", None))
        else:
            spec = shortcut_spec(self.base_dir, python_exe=self.python_exe)
        runner = self.ps_runner

        def worker():
            result = apply_shortcut(folder, enabled, spec=spec, runner=runner)
            payload = {"folder": folder, "enabled": bool(enabled)}
            payload.update(result)
            self.ui_queue.put(("shortcut_result", payload))

        threading.Thread(target=worker, name=f"shortcut-{folder}", daemon=True).start()

    def _apply_shortcut_result(self, data: dict) -> None:
        folder = data.get("folder")
        ok = bool(data.get("ok"))
        exists = bool(data.get("exists"))
        switch = getattr(self, "desktop_switch", None) if folder == "desktop" else getattr(self, "startup_switch", None)
        name = "바탕화면 아이콘" if folder == "desktop" else "시작 시 자동 실행"
        if folder in ("desktop", "startup"):
            self.shortcut_state[folder] = exists
        if switch is not None:
            switch.set(exists)
        if ok:
            self.add_log("accept" if exists else "info", f"{name} {'생성됨' if exists else '삭제됨'}", show=False)
        else:
            err = str(data.get("error") or "").strip().replace("\n", " ")
            self.add_log("error", f"{name} 실패 — {err[:60] if err else 'PowerShell 오류'}")
            self._refresh_shortcut_state()

    def toggle_log_expand(self) -> None:
        """(v2 호환) 기록창 펼치기였던 버튼은 이제 설정 열기/접기입니다."""
        self.toggle_settings()

    def toggle_settings(self) -> None:
        """설정 열기 ▼ / 설정 접기 ▲ — 기본은 접힘(핵심만 보임). 상태는 gui_state.json 에 저장.

        v2.3.1: 펼치면 목표 크기로 늘고, 접으면 정확히 원래(접힘) 크기로 돌아온다.
        """
        if self.ui_locked:
            return
        self.settings_open = not self.settings_open
        update_state({"settings_open": self.settings_open}, self.state_path)
        self._refresh_ui("설정 펼침" if self.settings_open else "설정 접힘")
        self._apply_target_window_size()
        self._update_log_line_controls()
        # v2.4.1: 설정을 열어 잠깐 클램프했다가 닫으면 원래 골라 둔 단계로 다시 넓어진다
        self._pin_log_to_latest()

    def _on_ui_scale_slider(self, value: float, final: bool) -> None:
        """UI 배율 슬라이더 — 5단계(100/125/150/175/200%)로만 맞춰지고, 손을 떨 때 저장·재적용."""
        if self.ui_locked:
            return
        pct = snap_ui_scale_pct(value)
        try:
            self.scale_value_lbl.configure(text=f"{pct}%")
        except Exception:
            pass
        self._pending_ui_scale = pct
        if not final:
            return
        self.set_ui_scale(pct)

    def set_ui_scale(self, pct, rebuild: bool = True) -> int:
        """UI 배율을 바꾼다. 글꼴·여백·버튼·창 크기가 함께 바뀌고 gui_state.json 에 저장된다.

        v2.3.1: 키울 때도 줄일 때도 항상 새 배율의 목표 크기로 맞춘다 (200%→100% 원복).
        v2.4.1: 줄 수 단계(preferred_log_lines)는 그대로 두고, 화면에 들어가는 만큼만
        _max_fit_log_lines 로 잠깐 클램프해서 보여 준다 (배율 상한 없음).
        배율을 바꾼 직후에는 최근 기록을 항상 최신(맨 밑)으로 고정한다.
        """
        pct = snap_ui_scale_pct(pct)
        changed = pct != self.ui_scale_pct
        self.ui_scale_pct = pct
        update_state({"ui_scale_pct": pct}, self.state_path)
        self.base_w = int(round(BASE_WINDOW_W * self.scale * self.ui_factor))
        self.base_h = int(round(BASE_WINDOW_H * self.scale * self.ui_factor))
        if rebuild:
            self._refresh_ui(f"UI 배율 {pct}%")
        if changed:
            # v2.4.1: 인위적 배율별 상한 없음 — 화면에 닿는 단계(_log_line_limit)를 넘으면
            # 그 단계로 클램프하고(200% 등), 아니면 고른 단계를 그대로 둔다.
            self._clamp_preferred_log_lines()
            self._apply_target_window_size()
            self._update_log_line_controls()
        # v2.4.1: 배율을 바꾼 직후(즉시 + after_idle) 최근 기록을 항상 맨 밑(최신)으로 고정
        self._pin_log_to_latest()
        return pct

    def _resize_for_scale(self) -> None:
        """새 UI 배율의 목표 크기로 창을 맞춘다 — 키울 때도, 줄일 때도 같은 기준 (v2.3.1)."""
        self._apply_target_window_size()

    # ----- 최근 기록 줄 수 (v2.4.1: LOG_LINE_STEPS 단계 — 1 ↔ 4 ↔ 8 ↔ 12 ↔ 16 ↔ 20) -----
    def _log_line_limit(self) -> int:
        """지금 화면(설정 닫힘 기준)에서 ▼ 로 올릴 수 있는 마지막 단계 (LOG_LINE_STEPS 안).

        절대 상한 20줄 · 실제 한도는 화면에 들어가는 만큼(_max_fit_log_lines).
        설정이 열려 잠깐 클램프된 상태에서도 단계 한도는 설정 닫힘 기준으로 계산해
        사용자가 고른 단계(preferred_log_lines)를 자유롭게 올릴 수 있게 한다.
        """
        try:
            fit = int(self._max_fit_log_lines(settings_open=False))
        except Exception:
            fit = MAX_LOG_LINES
        return log_line_step_limit(fit)

    def _clamp_preferred_log_lines(self) -> int:
        """골라 둔 단계가 지금 화면(설정 닫힘)에 안 들어가면 닿는 마지막 단계로 클램프·저장.

        v2.4.1: 배율을 키워서 화면이 부족해진 경우(200% 등)에만 쓰인다.
        설정을 열어 잠깐 클램프되는 경우에는 preferred_log_lines 를 건드리지 않는다.
        """
        limit = self._log_line_limit()
        cur = snap_log_visible_lines(getattr(self, "preferred_log_lines", DEFAULT_LOG_LINES))
        if cur > limit:
            cur = limit
            self.preferred_log_lines = cur
            update_state({"log_visible_lines": cur}, self.state_path)
        return cur

    def decrease_log_lines(self) -> None:
        """최근 기록 ▲ — 이전 단계로 한 단계 줄인다 (1 ↔ 4 ↔ 8 ↔ 12 ↔ 16 ↔ 20 · 최소 1줄).

        v2.3.2: 화면이 잠겨 있어도 [▲/▼] 최근 기록 버튼은 잠기지 않고 그대로 동작한다.
        """
        cur = snap_log_visible_lines(self.preferred_log_lines)
        nxt = prev_log_step(cur)
        if nxt == cur:
            self._update_log_line_controls()
            return
        self.set_log_visible_lines(nxt)

    def increase_log_lines(self) -> None:
        """최근 기록 ▼ — 다음 단계로 한 단계 늘린다 (화면에 닿는 단계까지 · 절대 상한 20줄).

        v2.3.2: 화면이 잠겨 있어도 [▲/▼] 최근 기록 버튼은 잠기지 않고 그대로 동작한다.
        v2.4.1: 인위적 배율별 상한 없이 _max_fit_log_lines(설정 닫힘) 안에서 닿는
        단계까지 넉넉하게 늘린다 (예: 200%에서도 4줄 → 8줄 …).
        """
        cur = snap_log_visible_lines(self.preferred_log_lines)
        limit = self._log_line_limit()
        nxt = next_log_step(cur, max_fit=self._max_fit_log_lines(settings_open=False))
        if nxt <= cur or nxt > limit:
            self._update_log_line_controls()
            return
        self.set_log_visible_lines(nxt)

    def set_log_visible_lines(self, value) -> int:
        """최근 기록 줄 수(원하는 단계) 설정·저장·창 크기 적용 (gui_state.json 의 log_visible_lines).

        v2.4.1: LOG_LINE_STEPS (1·4·8·12·16·20) 중 가장 가까운 단계로 맞추고,
        지금 화면에 닿는 마지막 단계(_log_line_limit)를 넘으면 그 단계로 클램프한다.
        """
        lines = snap_log_visible_lines(value)
        limit = self._log_line_limit()
        if lines > limit:
            lines = limit
        self.preferred_log_lines = lines
        update_state({"log_visible_lines": lines}, self.state_path)
        self._apply_target_window_size()
        self._update_log_line_controls()
        self.add_log("info", f"최근 기록 {lines}줄", show=False)
        return lines

    def _update_log_line_controls(self) -> None:
        """최근 기록 ▲/▼ 버튼 활성 상태와 'N줄' 표시를 갱신한다 (v2.4.1 단계 방식)."""
        cur = snap_log_visible_lines(self.preferred_log_lines)
        limit = self._log_line_limit()
        at_less = (cur <= MIN_LOG_LINES)
        at_more = (cur >= limit)
        pal = getattr(self, "pal", None) or {}
        lbl = getattr(self, "log_lines_lbl", None)
        if lbl is not None:
            try:
                limited = cur >= limit
                lbl.configure(text=(f"{cur}줄(최대)" if limited else f"{cur}줄"))
            except Exception:
                pass
        for btn, disabled in ((getattr(self, "log_less_btn", None), at_less),
                              (getattr(self, "log_more_btn", None), at_more)):
            if btn is None:
                continue
            try:
                if disabled:
                    # v2.4.2: 카드 배경 위에서도 또렷한 비활성 글씨색
                    btn.configure(state="disabled", disabledforeground=self._disabled_fg(btn, pal.get("card")))
                else:
                    btn.configure(state="normal")
            except Exception:
                pass

    def _refresh_ui(self, log_text: str = "") -> None:
        """테마·배율·설정 접기처럼 화면 전체를 다시 그려야 하는 경우의 공통 절차."""
        self._remember_scroll()
        self._build_ui()
        self._style_mode_buttons()
        self._update_badge()
        self._update_main_button()
        self._apply_lock_state()
        self._update_count()
        self._render_logs()
        self._update_log_line_controls()
        self._apply_panel_heights(self._geometry[1])
        self._restore_scroll()
        self._update_window_rect()
        # v2.4.1: 다시 그린 직후 최근 기록은 항상 최신(맨 밑)으로 고정
        self._pin_log_to_latest()
        if log_text:
            self.add_log("info", log_text, show=False)

    def toggle_theme(self) -> None:
        """(☀/☾ 버튼 호환) 다크 ↔ 일반 모드를 번갈아 바꿉니다."""
        self.set_theme("light" if self.theme == "dark" else "dark")

    def set_theme(self, theme: str) -> bool:
        """화면 테마 (v2.3) — 'dark'(다크 모드) | 'light'(일반 모드)로 바꾼다.

        [설정 열기] 안의 [다크 모드] · [일반 모드] 버튼이 이 함수를 부릅니다.
        누르면 즉시 전체 화면이 바뀌고 gui_state.json 의 theme 에 저장됩니다.
        잠금 중에는 바꿀 수 없습니다.
        """
        if self.ui_locked:
            return False
        if theme not in ("dark", "light"):
            return False
        if theme == self.theme:
            return False
        self.theme = theme
        self.pal = PALETTES[self.theme]
        update_state({"theme": self.theme}, self.state_path)
        self._refresh_ui("화면 테마 — " + ("다크 모드" if self.theme == "dark" else "일반 모드"))
        return True

    def reset_count(self) -> None:
        if self.ui_locked:
            return
        self.counter.reset()
        self.app_counts.reset()
        self._update_count()
        self.add_log("info", "오늘 접수 건수 초기화")

    def refresh_templates(self) -> None:
        """templates 폴더·config.json 을 다시 읽어 화면(슬라이더·스위치·사진 장수)에 반영한다."""
        if self.ui_locked:
            return
        self.engine.reload()
        self._sync_from_engine()
        self._load_config_values()
        self._refresh_ui()
        total = sum(self.counts.values())
        self.add_log("info", f"새로고침 — 사진 {total}장", show=False)

    # ----- 버튼 사진 추가/변경 -----
    def launch_capture(self) -> None:
        if self.ui_locked:
            return
        # v2.5.0: 설치본(PyInstaller)에서는 capture_button.py 가 resource_dir 에 번들되어 있고
        # 파이썬이 없는 PC 라, 자기 자신(주문자동수락.exe)을 --capture 로 실행한다.
        script = self.resource_dir / "capture_button.py"
        if not script.is_file():
            script = self.base_dir / "capture_button.py"
        is_frozen = bool(getattr(getattr(self, "paths", None), "frozen", False))
        if not is_frozen and not script.is_file():
            self.add_log("error", "capture_button.py 없음")
            self._show_message("파일 없음", "같은 폴더에서 capture_button.py 를 찾지 못했습니다.")
            return
        if self.capture_proc is not None and self.capture_proc.poll() is None:
            self.add_log("info", "이미 캡처 창이 열려 있음", show=False)
            return
        env = dict(os.environ)
        env["OAA_DATA_DIR"] = str(self.base_dir)   # templates\ 를 사용자 데이터 폴더에 저장
        kwargs = {"cwd": str(self.base_dir), "env": env}
        if os.name == "nt":
            kwargs["creationflags"] = getattr(subprocess, "CREATE_NEW_CONSOLE", 0)
        if is_frozen:
            cmd = [sys.executable, "--capture"]
        else:
            python_exe = resolve_console_python()
            cmd = [python_exe, str(script)]
        try:
            self.capture_proc = subprocess.Popen(cmd, **kwargs)
        except OSError as exc:
            self.capture_proc = None
            self.add_log("error", "캡처 실행 실패")
            self._show_message("실행 실패", "버튼 사진 캡처 도구를 실행하지 못했습니다.\n" + str(exc))
            return
        # 사진을 캡처하는 동안에는 감시를 잠시 멈춘다 (오버레이 위로 엉뚱한 클릭이 나가지 않게)
        self.capture_auto_paused = bool(self.running)
        if self.running:
            self.running = False
            self._pause_runtime_timing()
            self.engine.set_paused(True)
        self._update_badge()
        self._update_main_button()
        self.add_log("info", "버튼 사진 캡처 중 — 감시 멈춤", show=False)
        self.root.after(500, self._watch_capture)

    def _watch_capture(self) -> None:
        if self._quitting:
            return
        proc = self.capture_proc
        if proc is None:
            return
        if proc.poll() is None:
            self.root.after(500, self._watch_capture)
            return
        self.capture_proc = None
        self.engine.reload()
        self._sync_from_engine()
        self._render_app_counts()
        total = sum(self.counts.values())
        self.add_log("info", f"버튼 사진 갱신 — 사진 {total}장")
        if self.capture_auto_paused:
            self.capture_auto_paused = False
            self.set_running(True, announce=False)
            self.add_log("info", "감시 다시 시작")
        self._update_badge()
        self._update_main_button()

    # ----- 업데이트 (GitHub Releases) -----
    def _update_status_for(self, data: dict) -> str:
        """업데이트 확인 결과 → 헤더 오른쪽 상태 문구 (v2.3.2)."""
        if not data.get("configured", False):
            return UPDATE_STATUS_UNCONFIGURED
        if data.get("ok"):
            return UPDATE_STATUS_NEEDED if data.get("available") else UPDATE_STATUS_LATEST
        return UPDATE_STATUS_FAILED

    def _set_update_status(self, text: str) -> None:
        """헤더 오른쪽 상태 문구를 바꾼다 (문자열은 더시 그려도 유지)."""
        self.update_status_text = str(text or "")
        lbl = getattr(self, "update_status_lbl", None)
        if lbl is not None:
            try:
                lbl.configure(text=self.update_status_text)
            except Exception:
                pass

    def _auto_check_update(self) -> None:
        """앱 시작 1.5초 뒤 조용히 1회 자동 확인 — 실패해도 팝업 없이 상태 문구만 바꿔 준다."""
        self._auto_check_job = None
        if self._quitting:
            return
        self.check_update(silent=True)

    # ----- v2.5.0: 원격 스위치 · 공지 (status.json) -----
    def _auto_check_status(self) -> None:
        """앱 시작 1.5초 뒤 백그라운드 스레드로 status.json 을 조용히 1회 확인한다."""
        self._auto_status_job = None
        if self._quitting:
            return
        self.check_remote_status()

    def check_remote_status(self) -> None:
        """원격 status.json 확인 — 백그라운드 스레드로 돌리고, 실패해도 앱을 막지 않는다."""
        upd = self.updater
        if self._quitting or self._status_busy:
            return
        if upd is None or not hasattr(upd, "check_remote_status"):
            return
        self._status_busy = True
        cfg_path = self.base_dir / "update_config.json"

        def worker():
            try:
                cfg = upd.load_update_config(cfg_path)
                result = upd.check_remote_status(cfg, local_version=APP_VERSION,
                                                 timeout=STATUS_CHECK_TIMEOUT_SEC)
            except Exception:
                # 어떤 오류에도 조용히 "성공하지 않음"으로 — 앱을 막지 않는다
                result = {"ok": False, "enabled": True, "blocked": False,
                          "update_required": False, "min_version": "",
                          "notice_title": "", "notice_message": "", "contact_note": ""}
            self.ui_queue.put(("status_checked", dict(result or {})))

        threading.Thread(target=worker, name="status-check", daemon=True).start()

    def _handle_status_checked(self, data: dict) -> None:
        """원격 status.json 결과 처리.

        · ok=False (오프라인·404·JSON 오류·타임아웃) → 아무 일도 하지 않는다 (정상 실행)
        · enabled=false → 안내 팝업 + 감시 자동 일시정지 + [시작] 버튼 비활성 (원격 종료 스위치)
        · enabled=true 이고 notice_message 가 있으면 실행 중 1회 공지 팝업 (감시는 정상)
        · min_version 이 현재 버전보다 높으면 "새 필수 업데이트가 있습니다" 안내 (1회)
        """
        self._status_busy = False
        data = dict(data or {})
        self.last_remote_status = data
        if not data.get("ok"):
            return  # 실패/오프라인: 조용히 정상 작동
        contact = str(data.get("contact_note") or "").strip()
        if contact:
            self.contact_note = contact
        if data.get("blocked") or data.get("enabled") is False:
            self._apply_remote_block(data)
            return
        notice_message = str(data.get("notice_message") or "").strip()
        update_required = bool(data.get("update_required"))
        if not notice_message and not update_required:
            return
        if self.remote_notice_shown:
            return
        self.remote_notice_shown = True
        title, text = self._remote_notice_text(data)
        if text:
            # v2.5.1: 공지·필수 업데이트 안내는 오류가 아니므로 파란 i(showinfo)로 띄운다
            self._show_message(title, text, kind="info")

    def _remote_notice_text(self, data: dict) -> tuple:
        """status 결과 → (팝업 제목, 팝업 내용)."""
        data = data or {}
        notice_message = str(data.get("notice_message") or "").strip()
        notice_title = str(data.get("notice_title") or "").strip()
        update_required = bool(data.get("update_required"))
        min_version = str(data.get("min_version") or "").strip()
        parts = []
        if notice_message:
            parts.append(notice_message)
        if update_required:
            parts.append(
                f"새 필수 업데이트가 있습니다. (필요: v{min_version} · 지금: v{APP_VERSION})\n"
                "[업데이트 확인] 버튼을 눌러 새 버전으로 업데이트해 주세요."
            )
        if notice_message:
            title = notice_title or STATUS_NOTICE_TITLE
        else:
            title = STATUS_REQUIRED_UPDATE_TITLE
        return title, "\n\n".join(parts)

    def _apply_remote_block(self, data: dict) -> None:
        """원격 종료 스위치(enabled=false) — 감시를 자동 일시정지하고 시작을 막는다."""
        self.remote_blocked = True
        if self.running:
            self.set_running(False, announce=False)
            self.add_log("error", "공식 배포 중단 — 감시 자동 일시정지")
        try:
            self._update_badge()
        except Exception:
            pass
        self._update_main_button()
        if self.remote_notice_shown:
            return
        self.remote_notice_shown = True
        data = data or {}
        title = str(data.get("notice_title") or "").strip() or STATUS_BLOCK_TITLE
        message = str(data.get("notice_message") or "").strip() or STATUS_BLOCK_MESSAGE
        # v2.5.1: 원격 종료 안내도 오류가 아니라 공지이므로 파란 i(showinfo)로 띄운다
        self._show_message(title, message, kind="info")

    def check_update(self, silent: bool = False) -> None:
        """[업데이트 확인] — 주소가 없으면 크래시 없이 안내만 한다.

        silent=True 는 앱 시작 직후 자동 확인용: 잠금 중에도 돌고, 팝업·로그 없이
        헤더 상태 문구만 바꿉니다.
        """
        if self.ui_locked and not silent:
            return
        if self._update_busy:
            if not silent:
                self.add_log("info", "이미 업데이트 확인 중", show=False)
            return
        upd = self.updater
        if upd is None:
            if silent:
                self._set_update_status(UPDATE_STATUS_FAILED)
                return
            self.add_log("error", "updater.py 없음 — 자동 업데이트를 쓸 수 없음")
            self._show_message("파일 없음", "같은 폴더에서 updater.py 를 찾지 못했습니다.")
            return
        self._update_busy = True
        self._set_update_status(UPDATE_STATUS_CHECKING)
        if not silent:
            self.add_log("info", "업데이트 확인 중…", show=False)
        cfg_path = self.base_dir / "update_config.json"

        def worker():
            try:
                cfg = upd.load_update_config(cfg_path)
                # v2.5.2: 설치본(.exe)은 %APPDATA% 의 update_config.json 이 옛 버전(2.5.1)을 가리킬 수 있다.
                # 지금 실행 중인 APP_VERSION 으로 비교해야 같은 버전을 "새 버전"으로 계속 안내하지 않는다.
                cfg["current_version"] = APP_VERSION
                result = upd.check_for_update(cfg)
            except Exception as exc:  # 어떤 상황에서도 창이 꺼지지 않게
                result = {"ok": False, "available": False, "configured": True,
                          "message": f"업데이트 확인 실패: {exc}"}
            payload = dict(result)
            payload["_silent"] = bool(silent)
            self.ui_queue.put(("update_checked", payload))

        threading.Thread(target=worker, name="update-check", daemon=True).start()

    def _handle_update_checked(self, data: dict) -> None:
        self._update_busy = False
        message = str(data.get("message") or "")
        silent = bool(data.get("_silent"))
        self._set_update_status(self._update_status_for(data))
        if silent:
            return  # 자동 확인: 헤더 상태 문구만 조용히 바꿔 둔다 (팝업·기록 없음)
        if data.get("available"):
            self.add_log("test", f"새 버전 v{data.get('remote_version')} 있음")
            if self._installer_update_available(data):
                # v2.5.2: 설치본(.exe) — 새 설치 파일을 내려받아 자동 설치·재실행
                prompt = (
                    message
                    + f"\n\n새 버전 v{data.get('remote_version')} 설치 파일을 내려받아 자동으로 설치할까요?\n"
                    "· 내려받는 동안 10~30초 정도 걸립니다.\n"
                    "· 설치 화면이 뜨면 [예]를 눌러 주세요. 자동으로 설치되고, 끝나면 프로그램이 저절로 다시 켜집니다.\n"
                    "· 설정과 버튼 사진은 그대로 남습니다."
                )
            else:
                prompt = message + "\n\n지금 내려받아 적용할까요?"
            if not self._ask_yes_no("업데이트", prompt):
                self.add_log("info", "업데이트 취소", show=False)
                return
            if self._installer_update_available(data):
                self._start_installer_update(data)
            else:
                self._start_update_download(data.get("manifest") or {})
            return
        level = "info" if data.get("ok") or not data.get("configured") else "error"
        self.add_log(level, message.replace("\n", " ") if message else "업데이트 확인 완료")
        # v2.5.1: 최신 버전·주소 미설정 같은 정상 안내는 파란 i(showinfo), 진짜 실패만 빨간 X
        self._show_message("업데이트 확인", message, kind="info" if level == "info" else "error")

    def _start_update_download(self, manifest: dict) -> None:
        upd = self.updater
        if upd is None:
            return
        self._update_busy = True
        self.add_log("info", "새 버전을 내려받는 중…", show=False)
        cfg_path = self.base_dir / "update_config.json"
        base = self.base_dir

        def worker():
            try:
                cfg = upd.load_update_config(cfg_path)
                report = upd.download_and_apply(cfg, manifest, base_dir=base)
            except Exception as exc:
                report = {"ok": False, "message": f"업데이트 적용 실패: {exc}",
                          "rolled_back": False}
            self.ui_queue.put(("update_applied", report))

        threading.Thread(target=worker, name="update-apply", daemon=True).start()

    def _is_frozen_app(self) -> bool:
        """v2.5.2 — PyInstaller 설치본(.exe)으로 실행 중인지."""
        if getattr(getattr(self, "paths", None), "frozen", False):
            return True
        return bool(getattr(sys, "frozen", False))

    def _installer_update_available(self, data: dict) -> bool:
        """v2.5.2 — 설치본(.exe) 자동 업데이트를 쓸지 결정한다.

        설치본(.exe)으로 실행 중이고(결과의 is_frozen 또는 실행 경로 기준) 새 설치 파일 주소가 있을 때만 True.
        파이썬(.py) 실행이거나 installer_url 이 없으면 예전 .zip 업데이트를 쓴다.
        """
        data = data or {}
        frozen = bool(data.get("is_frozen")) or self._is_frozen_app()
        return bool(frozen and str(data.get("installer_url") or "").strip())

    def _start_installer_update(self, data: dict) -> None:
        """v2.5.2 — 설치본 자동 업데이트: 새 OrderAutoAccept_Setup.exe 내려받기 → 실행.

        스레드에서 updater.download_installer_to_temp() → updater.launch_installer() 를 호출하고
        결과를 ui_queue 로 보낸다. 성공하면 _handle_installer_ready 가 앱을 스스로 종료한다.
        """
        upd = self.updater
        if upd is None:
            self._update_busy = False
            return
        self._update_busy = True
        self._set_update_status(UPDATE_STATUS_DOWNLOADING)
        self.add_log("info", "새 버전 설치 파일을 내려받는 중…", show=False)
        url = str(data.get("installer_url") or "")
        sha = str(data.get("installer_sha256") or "")
        remote = str(data.get("remote_version") or "")

        def worker():
            try:
                installer = upd.download_installer_to_temp(url, expected_sha256=sha)
                report = dict(upd.launch_installer(installer, silent=True) or {})
                report.setdefault("ok", True)
                report["installer_path"] = str(installer)
                report["remote_version"] = remote
            except Exception as exc:
                report = {"ok": False, "message": f"설치 파일을 내려받아 실행하지 못했습니다: {exc}",
                          "remote_version": remote}
            self.ui_queue.put(("installer_update", report))

        threading.Thread(target=worker, name="update-installer", daemon=True).start()

    def _handle_installer_ready(self, data: dict) -> None:
        """v2.5.2 — 설치 파일 실행 결과.

        성공: 헤더 문구를 '설치 실행 중...' 으로 바꾸고 잠시 뒤(1.2초) 앱을 스스로 종료한다.
          → Inno Setup 이 Program Files 의 .exe 를 덮어쓸 수 있고, 설치가 끝나면 setup.iss [Run] 이
            Check: WizardSilent 로 프로그램을 다시 실행한다.
        실패: 헤더 문구 '확인 실패' + 오류 안내(앱은 그대로).
        """
        self._update_busy = False
        data = dict(data or {})
        if not data.get("ok"):
            self._set_update_status(UPDATE_STATUS_FAILED)
            self.add_log("error", "업데이트 설치 파일 실행 실패")
            self._show_message("업데이트", str(data.get("message") or "설치 파일을 실행하지 못했습니다."))
            return
        remote = str(data.get("remote_version") or "")
        self._set_update_status(UPDATE_STATUS_INSTALLING)
        self.add_log("accept", f"v{remote} 자동 설치 시작 — 잠시 뒤 자동으로 다시 켜집니다")
        try:
            self._installer_quit_job = self.root.after(INSTALLER_QUIT_DELAY_MS, self.quit)
        except Exception:
            self.quit()

    def _handle_update_applied(self, data: dict) -> None:
        self._update_busy = False
        if data.get("ok"):
            self.add_log("accept", f"업데이트 적용 — v{data.get('new_version')}")
            self._show_message(
                "업데이트",
                f"새 버전 v{data.get('new_version')} 을 적용했습니다.\n"
                "프로그램을 꺼다 다시 캐면 새 버전으로 뜨게 됩니다.\n"
                f"설정과 버튼 사진은 그대로 두었습니다.\n(백업: {data.get('backup_dir')})",
                kind="info",  # v2.5.1: 성공 안내는 파란 i(showinfo)
            )
        else:
            self.add_log("error", "업데이트 적용 실패")
            self._show_message("업데이트", str(data.get("message") or "적용하지 못했습니다."))

    # ----- 종료 -----
    def request_quit(self, _event=None) -> bool:
        """창 닫기(X) — 정말 종료할지 한 번 묻는다 (v2.3.1).

        messagebox.askyesno("주문자동수락", "프로그램을 종료하시겠습니까?", parent=self.root)
          · 예     → quit() : 감시 중지 · 상태 저장 후 정상 종료
          · 아니오 → 아무것도 닫지 않고 그대로 유지
        (F10 단축키는 비상 종료라 기존처럼 확인 없이 바로 quit() 를 부른다)
        """
        if self._quitting:
            return False
        answer = False
        try:
            answer = bool(self._ask_yes_no(APP_NAME, "프로그램을 종료하시겠습니까?"))
        except Exception:
            answer = False
        if not answer:
            self.add_log("info", "종료 취소", show=False)
            return False
        self.quit()
        return True

    def quit(self, _event=None) -> None:
        if self._quitting:
            return
        self._quitting = True
        # v2.3.2: 러닝타임·자동 업데이트 확인 예약 취소
        for _job in ("_runtime_job", "_auto_check_job", "_geometry_job", "_auto_status_job",
                     "_installer_quit_job"):
            job = getattr(self, _job, None)
            if job is not None:
                try:
                    self.root.after_cancel(job)
                except Exception:
                    pass
                setattr(self, _job, None)
        self._save_geometry()  # 마지막 위치·크기를 남겨 다음 실행 때 그 자리에 뜨게
        # v2.2: 위젯 점멸 타이머 취소 + 위젯 창 닫기 (마지막 위치는 끌 때 이미 저장됨)
        if self.widget is not None:
            if self.widget_mode or getattr(self.widget, "_visible", False) or self.saved_widget_pos:
                try:
                    self._on_widget_moved(self.widget._x, self.widget._y)
                except Exception:
                    pass
            try:
                self.widget.destroy()
            except Exception:
                pass
        self._unhook_hotkeys()
        # v2.5.4: 열려 있는 캡처 안내 창도 함께 닫는다
        _guide = getattr(self, "guide_win", None)
        if _guide is not None:
            try:
                _guide.close()
            except Exception:
                pass
        self.guide_win = None
        try:
            self.engine.stop()
        except Exception:
            pass
        try:
            self.root.destroy()
        except Exception:
            pass


def resolve_console_python(exe=None, is_windows=None, which=None) -> str:
    """버튼 캡처(capture_button.py)는 콘솔 창에서 번호·이름을 입력받는다.

    gui.pyw 가 pythonw.exe 로 돌고 있으면 같은 폴더의 python.exe 를 찾아 실행한다.
    """
    exe_path = Path(exe or sys.executable)
    if is_windows is None:
        is_windows = (os.name == "nt")
    which = which or shutil.which
    if is_windows and exe_path.name.lower() == "pythonw.exe":
        sibling = exe_path.with_name("python.exe")
        if sibling.exists():
            return str(sibling)
        found = which("python")
        if found:
            return found
    return str(exe_path)


# --------------------------------------------------------------------------
# 10) 시작 (pythonw gui.pyw)
# --------------------------------------------------------------------------
def _write_error_log(base_dir: Path, text: str) -> None:
    try:
        path = Path(base_dir) / "logs" / "gui_error.log"
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(time.strftime("[%Y-%m-%d %H:%M:%S] ") + text + "\n")
    except OSError:
        pass


def _show_fatal(base_dir: Path, message: str) -> None:
    _write_error_log(base_dir, message)
    try:
        import tkinter as _tk
        from tkinter import messagebox
        holder = _tk.Tk()
        holder.withdraw()
        messagebox.showerror(APP_NAME, message, parent=holder)
        holder.destroy()
    except Exception:
        pass


def _run_capture_mode() -> int:
    """v2.5.0 — 설치본(PyInstaller)에서 [버튼 사진 추가/변경] 을 누르면 --capture 로 실행된다.

    창 없는 exe(console=False)라 콘솔을 새로 붙이고(AllocConsole) capture_button.py 를
    실행한다. templates\\ 는 OAA_DATA_DIR(사용자 데이터 폴더)에 저장된다.
    """
    paths = resolve_paths()
    script = paths.resource_dir / "capture_button.py"
    if not script.is_file():
        script = paths.data_dir / "capture_button.py"
    if not script.is_file():
        return 1
    os.environ["OAA_DATA_DIR"] = str(paths.data_dir)
    if os.name == "nt":
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            if not kernel32.GetConsoleWindow():
                kernel32.AllocConsole()
            sys.stdin = open("CONIN$", "r", encoding="utf-8", errors="replace")
            sys.stdout = open("CONOUT$", "w", encoding="utf-8", errors="replace")
            sys.stderr = open("CONOUT$", "w", encoding="utf-8", errors="replace")
        except Exception:
            pass
    try:
        spec = importlib.util.spec_from_file_location("oaa_capture_main", str(script))
        if spec is None or spec.loader is None:
            return 1
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        return int(module.main() or 0)
    except Exception:
        return 1


def run_gui(base_dir: Path | None = None, paths: AppPaths | None = None) -> int:
    global tk, tkfont, ToggleSwitch, StatusBadge, Slider
    # v2.5.0: paths 가 없으면 실행 환경을 보고 고른다 (Program Files/PyInstaller → %APPDATA%)
    if paths is None:
        paths = resolve_paths(app_dir=base_dir) if base_dir is not None else resolve_paths()
    base_dir = paths.data_dir

    # v2.2: tk.Tk() 로 창을 만들기 전에 Windows 작업표시줄 그룹 ID 를 먼저 지정
    # (이게 없으면 작업표시줄에 pythonw.exe 기본 뱀 아이콘으로 뜬다)
    set_windows_app_user_model_id()

    core = load_core(paths.resource_dir)
    if core is None:
        _show_fatal(
            base_dir,
            "main.py 를 찾지 못했습니다.\n\n"
            "gui.pyw 는 주문자동수락 폴더(main.py, config.json, templates, capture_button.py 가 있는 곳)에 "
            "넣어 실행해 주세요.",
        )
        return 1
    import_error = getattr(core, "_IMPORT_ERROR", None)
    if import_error is not None:
        _show_fatal(
            base_dir,
            "필요한 패키지를 불러오지 못했습니다.\n프로그램을 다시 설치해 주세요.\n\n" + str(import_error),
        )
        return 1

    try:
        import tkinter as _tk
        from tkinter import font as _tkfont
    except Exception as exc:
        _show_fatal(base_dir, "tkinter(파이썬 기본 창 도구)를 불러오지 못했습니다.\n" + str(exc))
        return 1

    tk = _tk
    tkfont = _tkfont
    ToggleSwitch, StatusBadge, Slider = _define_widget_classes(tk, tkfont)

    root = tk.Tk()
    app = MiniApp(root, core, base_dir, paths=paths)
    try:
        root.mainloop()
    except KeyboardInterrupt:
        app.quit()
    return 0


def main() -> int:
    if "--capture" in sys.argv:
        return _run_capture_mode()
    paths = resolve_paths()
    try:
        return run_gui(paths=paths)
    except Exception:
        import traceback
        detail = traceback.format_exc()
        _write_error_log(paths.data_dir, detail)
        try:
            import tkinter as _tk
            from tkinter import messagebox
            holder = _tk.Tk()
            holder.withdraw()
            messagebox.showerror(
                APP_NAME,
                "미니 창을 여는 중 오류가 났습니다.\n자세한 내용은 logs\\gui_error.log 를 확인해 주세요.",
                parent=holder,
            )
            holder.destroy()
        except Exception:
            pass
        return 1


if __name__ == "__main__":
    sys.exit(main())
