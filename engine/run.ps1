# Runs install.py with Python.  The installer needs only Python's standard library, so any
# Python 3.6+ will do: the one installed on this computer, or, if there is none, the official
# python.org build installed locally into .python next to install.bat (from its NuGet package:
# no setup program, no registry entries, no PATH change).  Delete .python to remove it.
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'   # the progress bar makes Invoke-WebRequest very slow
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$ver = '3.12.10'
$root = Split-Path -Parent $PSScriptRoot
$localDir = Join-Path $root '.python'
$local = Join-Path $localDir 'python.exe'

function Find-Python {
    # a real Python 3.6+ (skips the Microsoft Store "python" stub, which is no Python)
    $probe = 'import sys; print(sys.executable) if sys.version_info >= (3, 6) else sys.exit(1)'
    foreach ($c in @(@($local), @('py', '-3'), @('python'), @('python3'))) {
        try {
            $exe = $c[0]; $pre = @($c | Select-Object -Skip 1)
            $out = & $exe @pre -c $probe 2>$null
            if ($LASTEXITCODE -eq 0 -and $out -and (Test-Path ($out | Select-Object -Last 1))) {
                return ($out | Select-Object -Last 1)
            }
        } catch { }
    }
    return $null
}

# CDDA_TILESET_LOCAL_PYTHON=1 always uses the local Python (for testing that path)
$py = if ($env:CDDA_TILESET_LOCAL_PYTHON -eq '1' -and -not (Test-Path $local)) { $null } elseif ($env:CDDA_TILESET_LOCAL_PYTHON -eq '1') { $local } else { Find-Python }
if (-not $py) {
    $pkg = if ($env:PROCESSOR_ARCHITECTURE -eq 'ARM64' -or $env:PROCESSOR_ARCHITEW6432 -eq 'ARM64') { 'pythonarm64' } else { 'python' }
    Write-Host "Python was not found. Installing Python $ver locally in .python (one time, about 15 MB) ..."
    $tmp = Join-Path $root '.python-download'
    try {
        if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
        New-Item -ItemType Directory -Force $tmp | Out-Null
        $zip = Join-Path $tmp 'python.zip'
        Invoke-WebRequest "https://www.nuget.org/api/v2/package/$pkg/$ver" -OutFile $zip -UseBasicParsing
        # .NET's zip class, not Expand-Archive: that cmdlet breaks when PowerShell 7's module path leaks in
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        [IO.Compression.ZipFile]::ExtractToDirectory($zip, (Join-Path $tmp 'x'))
        $zipRoot = Join-Path $tmp 'x'
        if (Test-Path $localDir) { Remove-Item -Recurse -Force $localDir }
        Move-Item (Join-Path $zipRoot 'tools') $localDir
        Remove-Item -Recurse -Force $tmp
        $py = $local
    } catch {
        Write-Host "Could not install Python: $_"
        Write-Host 'The first run needs an internet connection if Python is not installed.'
        if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
        if (Test-Path $localDir) { Remove-Item -Recurse -Force $localDir }
        exit 1
    }
}
& $py (Join-Path $root 'install.py') @args
exit $LASTEXITCODE
