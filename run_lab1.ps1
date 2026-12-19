param([switch]$WithE1)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$evidence = 'reports\lab1\evidence'
New-Item -ItemType Directory -Force $evidence | Out-Null
function Require-Success([string]$Step) {
    if ($LASTEXITCODE -ne 0) { throw "Failed: $Step (exit $LASTEXITCODE)" }
}
function Invoke-Lab([string]$Log, [string[]]$Arguments) {
    Write-Host ('> ' + $python + ' ' + ($Arguments -join ' '))
    & $python @Arguments | Tee-Object (Join-Path $evidence $Log)
    Require-Success $Log
}
if (!(Test-Path '.\.venv\Scripts\python.exe')) {
    py -3.11 -m venv .venv
    Require-Success 'create venv (requires Python 3.11)'
}
$python = '.\.venv\Scripts\python.exe'
if (!$env:JAVA_HOME -or !(Test-Path (Join-Path $env:JAVA_HOME 'bin\java.exe'))) {
    throw 'Set JAVA_HOME to the JDK 17 directory first.'
}
& $python -m pip install -r requirements.txt
Require-Success 'pip install'
Write-Host ('JAVA_HOME=' + $env:JAVA_HOME)
& (Join-Path $env:JAVA_HOME 'bin\java.exe') -version
Require-Success 'java version'
& $python --version
Invoke-Lab 'pyspark_version.txt' @('-c', 'import pyspark; print(pyspark.__version__)')
Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version | Format-List
Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory | Format-List
Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors | Format-List
Invoke-Lab 'smoke_5.txt' @('scripts\lab1_smoke.py')
Invoke-Lab 'smoke_10.txt' @('scripts\lab1_smoke.py', '--groups', '10')
Copy-Item reports\lab1_environment*.json $evidence -Force
Invoke-Lab 'explore.txt' @('scripts\lab1_explore.py')
Invoke-Lab 'e2.txt' @('scripts\lab1_e2.py')
if ($WithE1) {
    Invoke-Lab 'e1_local1.txt' @('scripts\lab1_e1.py', 'local[1]')
    Invoke-Lab 'e1_local2.txt' @('scripts\lab1_e1.py', 'local[2]')
}
Write-Host "Done. Evidence: $evidence"
