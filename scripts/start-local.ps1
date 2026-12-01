param([int]$CentralPort=8000,[int]$FieldPort=8001)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $projectRoot
$pythonApp = Join-Path $projectRoot '.venv/Scripts/python.exe'
if (-not (Test-Path -LiteralPath $pythonApp)) { throw 'Créer .venv et installer requirements.lock avant démarrage. Voir README.md.' }
if (-not (Test-Path -LiteralPath '.env.local')) { throw 'Configurer .env.local et PostgreSQL/PostGIS avant démarrage. Voir README.md.' }
$pgBin = 'C:/Program Files/PostgreSQL/16/bin'
if (Test-Path -LiteralPath 'work/local/pgdata/PG_VERSION') {
    & "$pgBin/pg_ctl.exe" -D 'work/local/pgdata' status *> $null
    if ($LASTEXITCODE -ne 0) {
        $pg = Start-Process -FilePath "$pgBin/postgres.exe" -ArgumentList @('-D',('"'+(Join-Path $projectRoot 'work/local/pgdata')+'"'),'-h','127.0.0.1','-p','55432') -WorkingDirectory $projectRoot -WindowStyle Hidden -RedirectStandardOutput (Join-Path $projectRoot 'work/local/postgres-start.log') -RedirectStandardError (Join-Path $projectRoot 'work/local/postgres-start-err.log') -PassThru
    }
}
& $pythonApp manage.py check --database default
if ($LASTEXITCODE -ne 0) { throw 'Base indisponible ou configuration invalide. Consulter work/local/.' }
if (Get-NetTCPConnection -LocalPort $CentralPort,$FieldPort -State Listen -ErrorAction SilentlyContinue) { throw 'Un port est déjà utilisé. Réutiliser les services en cours ou exécuter stop-local.ps1.' }
$env:FIELD_APP_URL="http://127.0.0.1:$FieldPort/"
$env:CSRF_TRUSTED_ORIGINS="http://127.0.0.1:$FieldPort,http://localhost:$FieldPort"
$central=Start-Process -FilePath $pythonApp -ArgumentList @('manage.py','runserver',"127.0.0.1:$CentralPort",'--noreload') -WorkingDirectory $projectRoot -WindowStyle Hidden -RedirectStandardOutput (Join-Path $projectRoot 'work/local/central-out.log') -RedirectStandardError (Join-Path $projectRoot 'work/local/central-err.log') -PassThru
$env:BACKEND_URL="http://127.0.0.1:$CentralPort"
$field=Start-Process -FilePath $pythonApp -ArgumentList @('-m','waitress',"--listen=127.0.0.1:$FieldPort",'field_app.app:app') -WorkingDirectory $projectRoot -WindowStyle Hidden -RedirectStandardOutput (Join-Path $projectRoot 'work/local/field-out.log') -RedirectStandardError (Join-Path $projectRoot 'work/local/field-err.log') -PassThru
@{central=$central.Id;field=$field.Id} | ConvertTo-Json | Set-Content 'work/local/app-processes.json'
Write-Output "Central : http://127.0.0.1:$CentralPort/"
Write-Output "Terrain web : http://127.0.0.1:$FieldPort/"
Write-Output 'Accès de démonstration : work/local/ACCES_DEMO.txt. Services locaux, aucune publication.'
