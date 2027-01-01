; ============================================================
;  주문자동수락 v2.5.1 — Inno Setup 설치 스크립트
;  installer\build_installer.bat 이 이 파일을 자동으로 실행합니다.
;  (Inno Setup 6 이상: https://jrsoftware.org/isdl.php)
;  제작: Jay27.01.01 · 무단 재배포 금지
; ============================================================

#define MyAppName "주문자동수락"
#define MyAppVersion "2.5.1"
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
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: nowait postinstall skipifsilent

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
