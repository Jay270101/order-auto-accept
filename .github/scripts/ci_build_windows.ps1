# 주문자동수락 v2.5.1 — Windows 설치 파일 자동 빌드·릴리스 스크립트
# .github/workflows/build-windows.yml 에서 호출합니다.
#   · PyInstaller 로 installer/dist/주문자동수락 폴더를 만들고
#   · Inno Setup 으로 installer/dist/OrderAutoAccept_Setup.exe 를 만든 뒤
#   · build_release_assets.py 로 슬림 zip · version.json · release_body.md 를 만들고
#   · GitHub Release 에 OrderAutoAccept_Setup.exe · delivery-auto-accept-v2.zip · version.json 을 올립니다.
$ErrorActionPreference = 'Stop'

function Fail([string]$msg) {
  Write-Host "ERROR: $msg"
  exit 1
}

# ---- 1) Python 의존성 + PyInstaller ----
python -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { Fail 'pip upgrade failed' }
python -m pip install -r requirements.txt pyinstaller
if ($LASTEXITCODE -ne 0) { Fail 'pip install failed' }

# ---- 2) Inno Setup 설치(Chocolatey) ----
choco install innosetup -y --no-progress
if ($LASTEXITCODE -ne 0) { Write-Host 'choco install innosetup returned non-zero; will still look for ISCC.exe' }

$roots = @($env:ProgramFiles, ${env:ProgramFiles(x86)}, (Join-Path $env:LOCALAPPDATA 'Programs'))
$iscc = $null
foreach ($r in $roots) {
  if (-not $r) { continue }
  foreach ($v in 6, 7) {
    $p = Join-Path $r "Inno Setup $v\ISCC.exe"
    if ((-not $iscc) -and (Test-Path $p)) { $iscc = $p }
  }
}
if (-not $iscc) {
  $cmd = Get-Command ISCC.exe -ErrorAction SilentlyContinue
  if ($cmd) { $iscc = $cmd.Source }
}
if (-not $iscc) { Fail 'ISCC.exe (Inno Setup) not found' }
Write-Host "ISCC=$iscc"

# ---- 3) PyInstaller + Inno Setup ----
Push-Location installer
try {
  python -m PyInstaller --noconfirm --clean order_auto_accept.spec
  if ($LASTEXITCODE -ne 0) { Fail 'PyInstaller failed' }

  & $iscc setup.iss
  if ($LASTEXITCODE -ne 0) { Fail "Inno Setup failed with exit code $LASTEXITCODE" }

  $exe = Join-Path (Get-Location) 'dist\OrderAutoAccept_Setup.exe'
  if (-not (Test-Path $exe)) { Fail "설치 파일이 만들어지지 않았습니다: $exe" }
  $item = Get-Item $exe
  Write-Host "installer: $($item.FullName)  $($item.Length) bytes"
  if ($item.Length -lt 10MB) { Fail "설치 파일 크기가 너무 작습니다 ($($item.Length) bytes) — PyInstaller 결과가 빠졌을 수 있습니다" }
}
finally {
  Pop-Location
}

# ---- 4) 릴리스 태그 결정 ----
$tag = ''
if ($env:TAG_INPUT) { $tag = $env:TAG_INPUT.Trim() }
if ((-not $tag) -and ($env:REF_TYPE -eq 'tag')) { $tag = $env:REF_NAME }
if (-not $tag) {
  $ver = (Get-Content -Raw -Encoding UTF8 update_config.json | ConvertFrom-Json).current_version
  $tag = "v$ver"
}
if ($tag -notmatch '^v\d+\.\d+\.\d+$') { Fail "잘못된 릴리스 태그: $tag" }
Write-Host "release tag: $tag"

# ---- 5) 릴리스 산출물 (슬림 zip · version.json · release_body.md · exe 복사) ----
python .github/scripts/build_release_assets.py --tag $tag --out release
if ($LASTEXITCODE -ne 0) { Fail 'build_release_assets.py failed' }

# ---- 6) GitHub Release 게시 ----
$repo = $env:GITHUB_REPOSITORY
$files = @('release/OrderAutoAccept_Setup.exe', 'release/delivery-auto-accept-v2.zip', 'release/version.json')
gh release view $tag --repo $repo 2>$null | Out-Null
if ($LASTEXITCODE -eq 0) {
  Write-Host "release $tag already exists - updating assets"
  gh release upload $tag @files --repo $repo --clobber
  if ($LASTEXITCODE -ne 0) { Fail 'gh release upload failed' }
  gh release edit $tag --repo $repo --title "주문자동수락 $tag" --notes-file release/release_body.md
  if ($LASTEXITCODE -ne 0) { Fail 'gh release edit failed' }
}
else {
  gh release create $tag @files --repo $repo --title "주문자동수락 $tag" --notes-file release/release_body.md
  if ($LASTEXITCODE -ne 0) { Fail 'gh release create failed' }
}
Write-Host 'DONE'
