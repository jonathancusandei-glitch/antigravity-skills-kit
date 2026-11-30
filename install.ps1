# ==============================================================================
# Antigravity Skills Kit — Instalador para Windows
# Copia skills, agents e rules para %USERPROFILE%\.gemini\config sem apagar
# suas configurações pessoais ou chaves de API existentes.
# ==============================================================================
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

$KitRoot = $PSScriptRoot
$UserHome = [System.Environment]::GetFolderPath("UserProfile")
$TargetConfig = "$UserHome\.gemini\config"

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "Instalando Antigravity Skills Kit em $TargetConfig..." -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Cyan

if (-not (Test-Path $TargetConfig)) {
    New-Item -ItemType Directory -Path $TargetConfig -Force | Out-Null
}

foreach ($folder in @("skills", "agents", "rules")) {
    $src = Join-Path $KitRoot $folder
    $dst = Join-Path $TargetConfig $folder
    if (Test-Path $src) {
        Write-Host "`n[+] Copiando $folder -> $dst..." -ForegroundColor Yellow
        if (-not (Test-Path $dst)) { New-Item -ItemType Directory -Path $dst -Force | Out-Null }
        robocopy $src $dst /E /NP /NDL /NFL /XD node_modules .git | Out-Null
        Write-Host "    -> $folder instalado com sucesso!" -ForegroundColor Green
    }
}

$mcpTarget = Join-Path $TargetConfig "mcp_config.json"
$mcpExample = Join-Path $KitRoot "mcp_config.example.json"
if (-not (Test-Path $mcpTarget) -and (Test-Path $mcpExample)) {
    Copy-Item $mcpExample $mcpTarget
    Write-Host "`n[INFO] Template mcp_config.json criado em $mcpTarget." -ForegroundColor Yellow
    Write-Host "       Substitua os placeholders (<SEU_...>) pelas suas próprias chaves de API." -ForegroundColor Yellow
} else {
    Write-Host "`n[INFO] Seu mcp_config.json atual foi preservado." -ForegroundColor Gray
    Write-Host "       Consulte mcp_config.example.json para adicionar novos servidores MCP manualmente." -ForegroundColor Gray
}

Write-Host "`n==================================================================" -ForegroundColor Cyan
Write-Host "[SUCESSO] Antigravity Skills Kit instalado!" -ForegroundColor Green
Write-Host "Reinicie o Antigravity para carregar todas as skills e agentes." -ForegroundColor Green
Write-Host "==================================================================" -ForegroundColor Cyan
