# Instala as ferramentas externas dentro do repositorio. Uso: powershell -ExecutionPolicy Bypass -File .\instalar.ps1 [-SemBlender]
param([switch]$SemBlender)
$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$raiz = $PSScriptRoot; $ext = Join-Path $raiz 'ferramentas_externas'; $tmp = Join-Path $raiz 'temporarios'
if ($raiz -match '\s') { throw "O caminho '$raiz' tem espacos. Mova o repositorio para uma pasta sem espacos." }
New-Item -ItemType Directory -Force $ext, $tmp, (Join-Path $raiz 'segredos') | Out-Null

function Get-Arquivo($url, $destino, $bytes) {
  if ((Test-Path $destino) -and ((Get-Item $destino).Length -eq $bytes)) { return }
  Write-Host "Baixando $url"; & curl.exe -fL --retry 3 -o "$destino.parcial" $url
  if ($LASTEXITCODE -ne 0) { throw "Falhou o download de $url" }
  $n = (Get-Item "$destino.parcial").Length; if ($n -ne $bytes) { throw "Tamanho inesperado em ${url}: $n (esperado $bytes)" }
  Move-Item -Force "$destino.parcial" $destino
}
function Install-Pacote($url, $bytes, $pasta) {
  if (Test-Path (Join-Path $ext $pasta)) { Write-Host "Ja existe: $pasta"; return }
  $z = Join-Path $tmp "$pasta.zip"; Get-Arquivo $url $z $bytes
  # extrai em pasta provisoria: uma extracao interrompida nao passa por instalada
  $e = Join-Path $tmp "extrai_$pasta"; if (Test-Path $e) { Remove-Item -Recurse -Force $e }
  New-Item -ItemType Directory $e | Out-Null; & "$env:SystemRoot\System32\tar.exe" -xf $z -C $e
  if ($LASTEXITCODE -ne 0) { throw "Falhou a extracao de $z" }
  Move-Item (Join-Path $e $pasta) $ext; Remove-Item -Recurse -Force $e; Remove-Item $z
}

foreach ($p in 'git', 'node') { if (-not (Get-Command $p -ErrorAction SilentlyContinue)) { throw "Falta $p. Veja INSTALACAO.md, passo 1." } }
$venv = Join-Path $ext 'venv\Scripts\python.exe'
if (-not (Test-Path $venv)) {
  $ok = $false
  foreach ($c in @(@('py', '-3.12'), @('python'))) {
    if (-not (Get-Command $c[0] -ErrorAction SilentlyContinue)) { continue }
    $a = @($c | Select-Object -Skip 1); $v = ''
    try { $v = & $c[0] @a -c "import sys; print('%d.%d' % sys.version_info[:2])" } catch {}
    if ($v -eq '3.12') { & $c[0] @a -m venv (Join-Path $ext 'venv'); $ok = ($LASTEXITCODE -eq 0); break }
  }
  if (-not $ok) { throw 'Falta o Python 3.12. Veja INSTALACAO.md, passo 1.' }
}
& $venv -m pip install --disable-pip-version-check -r (Join-Path $raiz 'requirements.txt'); if ($LASTEXITCODE -ne 0) { throw 'Falhou o pip install.' }
Install-Pacote 'https://github.com/GyanD/codexffmpeg/releases/download/9.1/ffmpeg-9.1-essentials_build.zip' 119467219 'ffmpeg-9.1-essentials_build'
$k = Join-Path $ext 'kokoro_modelos'; New-Item -ItemType Directory -Force $k | Out-Null
$u = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0'
Get-Arquivo "$u/kokoro-v1.0.onnx" (Join-Path $k 'kokoro-v1.0.onnx') 325532387
Get-Arquivo "$u/voices-v1.0.bin" (Join-Path $k 'voices-v1.0.bin') 28214398
if (-not $SemBlender) { Install-Pacote 'https://download.blender.org/release/Blender5.2/blender-5.2.5-windows-x64.zip' 405726688 'blender-5.2.5-windows-x64' }
& $venv -X utf8 (Join-Path $raiz 'diagnostico.py'); exit $LASTEXITCODE
