param([switch]$Database)
$ErrorActionPreference='Stop'
$projectRoot=Split-Path -Parent $PSScriptRoot
$processFile=Join-Path $projectRoot 'work/local/app-processes.json'
if(Test-Path -LiteralPath $processFile){
    $owned=Get-Content -LiteralPath $processFile -Raw | ConvertFrom-Json
    foreach($processId in @($owned.central,$owned.field)){
        $item=Get-CimInstance Win32_Process -Filter "ProcessId=$processId" -ErrorAction SilentlyContinue
        if($item -and $item.ExecutablePath -eq (Join-Path $projectRoot '.venv\Scripts\python.exe') -and ($item.CommandLine -match 'manage.py.*runserver|field_app.app')){Stop-Process -Id $processId}
    }
}
if($Database -and (Test-Path -LiteralPath (Join-Path $projectRoot 'work/local/pgdata/PG_VERSION'))){
    & 'C:/Program Files/PostgreSQL/16/bin/pg_ctl.exe' -D (Join-Path $projectRoot 'work/local/pgdata') -m fast -w stop
}
Write-Output 'Services du projet arrêtés. Aucune autre instance PostgreSQL modifiée.'
