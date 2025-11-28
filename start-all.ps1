Write-Host "=== Iniciando ambiente Finance-MVP ===" -ForegroundColor Cyan

# 1) Ajustar políticas de execução (somente para esta sessão)
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force

# 2) Carregar variáveis do .env
Write-Host "`nCarregando variáveis do .env ..." -ForegroundColor Yellow
Get-Content .\.env | ForEach-Object {
    if (-not ($_ -match '^\s*#') -and ($_ -match '=')) {
        $parts = $_ -split '=',2
        $name  = $parts[0].Trim()
        $value = $parts[1].Trim()
        Set-Item -Path env:$name -Value $value
    }
}

Write-Host "Variáveis carregadas com sucesso." -ForegroundColor Green

# 3) Iniciar Docker Compose
Write-Host "`nSubindo containers Docker ..." -ForegroundColor Yellow
docker compose up -d --remove-orphans

# 4) Aguardar alguns segundos
Start-Sleep -Seconds 5

# 5) Testar backend
Write-Host "`nTestando backend (/ _health ) ..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod http://localhost:8000/_health -TimeoutSec 5
    Write-Host "Backend OK: $health" -ForegroundColor Green
} catch {
    Write-Host "Backend ainda não respondeu." -ForegroundColor Red
}

Write-Host "`n=== Ambiente iniciado ===" -ForegroundColor Cyan
