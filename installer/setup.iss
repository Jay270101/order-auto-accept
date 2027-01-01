; ============================================================
;  주문자동수락 v2.5.2 — Inno Setup 설치 스크립트
;  installer\build_installer.bat 이 이 파일을 자동으로 실행합니다.
;  (Inno Setup 6 이상: https://jrsoftware.org/isdl.php)
;  제작: Jay27.01.01 · 무단 재배포 금지
; ============================================================

#define MyAppName "주문자동수락"
#define MyAppVersion "2.5.2"
#define MyAppPublisher "Jay27.01.01"
#define MyCreatorNote "제작: Jay27.01.01 · 무단 재배포 금지"
#define MyAppURL "https://github.com/Jay270101/order-auto-accept"
#define MyAppExeName "주문자동수락.exe"

[Setup]
; AppId 는 이 프로그램 전용 고유 값 — 버전을 올려도 그대로 두어야 업데이트/제거가 이어집니다.
AppId={{8C6D2B0E-4F2A-4C6E-9B7A-2E5A1C3D7F10}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} v{#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppComments={#MyCreatorNote}
VersionInfoCompany={#MyAppPublisher}
VersionInfoDescription={#MyCreatorNote}
VersionInfoVersion={#MyAppVersion}
DefaultDirName=C:\Program Files\주문자동수락
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=admin
; v2.5.2: 자동 업데이트(/SILENT) 로 다시 설치할 때를 위해 명시한다.
;   CloseApplications=yes  → 설치할 파일을 쓰고 있는 앱(주문자동수락)이 아직 살아 있으면 닫는다. /SILENT 에서도 닫는다.
;   RestartApplications=yes → 닫은 앱을 설치 뒤 다시 켜도록 시도한다. 단, 이 기능은 RegisterApplicationRestart API 를
;                             쓰는 앱만 다시 켜므로, 우리 앱의 재실행은 아래 [Run] 의 Check: WizardSilent 줄이 맡는다.
CloseApplications=yes
RestartApplications=yes
OutputDir=dist
OutputBaseFilename=OrderAutoAccept_Setup
SetupIconFile=..\assets\order_auto_accept.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
UninstallDisplayName={#MyAppName}
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ShowLanguageDialog=auto

[Languages]
; 한국어: installer\Korean.isl 이 있으면 그것(최신 Inno Setup 에는 자체 한국어 파일이 들어 있음),
; 없으면 Inno Setup 에 기본 포함된 Korean.isl 을 씁니다.
#if FileExists(AddBackslash(SourcePath) + "Korean.isl")
Name: "korean"; MessagesFile: "Korean.isl"
#else
Name: "korean"; MessagesFile: "compiler:Languages\Korean.isl"
#endif
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: checkedonce
Name: "startupicon"; Description: "컴퓨터를 켜면 주문자동수락 자동 실행 (시작 프로그램 등록)"; GroupDescription: "추가 작업:"

[Files]
Source: "dist\{#MyAppName}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
; 시작 메뉴
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Comment: "{#MyCreatorNote}"
Name: "{group}\{cm:UninstallProgram,{#MyAppName}}"; Filename: "{uninstallexe}"
; 바탕화면 바로가기 (설치 화면에서 선택)
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Comment: "{#MyCreatorNote}"; Tasks: desktopicon
; 시작 시 자동 실행 (설치 화면에서 선택)
Name: "{userstartup}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: startupicon

[Run]
; 1) 보통 설치(마법사): 완료 화면에 "주문자동수락 실행" 체크박스를 띄운다 (예전과 같음).
;    /SILENT 에서는 skipifsilent 때문에 실행되지 않는다.
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: nowait postinstall skipifsilent
; 2) v2.5.2 자동 업데이트(/SILENT): /SILENT 에는 완료 화면이 없어 위 1)이 건너뛰어진다.
;    그래서 설치가 끝나면 곧바로 프로그램을 다시 실행하는 줄을 따로 둔다.
;      · Check: WizardSilent → /SILENT(또는 /VERYSILENT)일 때만 실행한다. 일반 설치는 위 1)만 실행한다.
;      · runasoriginaluser   → 설치(관리자) 권한이 아닌 원래 사용자 권한으로 프로그램을 켠다 (postinstall 이 아닌 줄의 기본값은 관리자 권한).
;      · nowait              → 설치가 프로그램을 기다리지 않고 바로 끝난다.
;    ※ /RESTARTAPPLICATIONS 만으로는 우리 앱이 다시 켜지지 않는다(RegisterApplicationRestart 미사용).
Filename: "{app}\{#MyAppExeName}"; Flags: nowait runasoriginaluser; Check: WizardSilent

[UninstallDelete]
; 제어판 [프로그램 추가/제거] 로 완전 삭제 — 사용자 설정(%APPDATA%\주문자동수락)도 함께 지운다.
Type: filesandordirs; Name: "{userappdata}\주문자동수락"

[Code]
procedure InitializeWizard();
begin
  WizardForm.WelcomeLabel2.Caption :=
    '주문자동수락 v{#MyAppVersion} 설치 마법사에 오신 것을 환영합니다.' + #13#10 + #13#10
    + '{#MyCreatorNote}' + #13#10 + #13#10
    + '배달앱(배민 · 쿠팡이츠 · 요기요 · 땡겨요) 주문을 자동으로 접수해 주는 프로그램입니다.';
end;
