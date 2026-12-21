param([switch]$Cleanup)

$ErrorActionPreference = 'Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_OS -ne 'Windows' -or
    $env:RUNNER_ENVIRONMENT -ne 'github-hosted' -or !$env:GITHUB_RUN_ID -or !$env:RUNNER_TEMP) {
    throw 'This fixture runs only on a GitHub-hosted Windows runner.'
}

# Use the built-in .NET Framework SqlClient, including its LocalDB provider.
if ($PSVersionTable.PSEdition -eq 'Core') {
    $params = @()
    if ($Cleanup) { $params += '-Cleanup' }
    & "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -NonInteractive -File $PSCommandPath @params
    if ($LASTEXITCODE -ne 0) { throw 'LocalDB fixture failed.' }
    return
}

$name = 'HKShopCI362'
$instance = Join-Path $env:LOCALAPPDATA "Microsoft\Microsoft SQL Server Local DB\Instances\$name"
$stamp = "$env:GITHUB_RUN_ID-$env:GITHUB_RUN_ATTEMPT-$env:GITHUB_JOB"
$marker = Join-Path $instance 'studio-ci-owner.txt'
$data = Join-Path $env:RUNNER_TEMP "$name-$stamp"
$tool = Get-ChildItem "$env:ProgramFiles\Microsoft SQL Server\*\Tools\Binn\SqlLocalDB.exe" -File -ErrorAction SilentlyContinue |
    Sort-Object FullName -Descending | Select-Object -First 1 -ExpandProperty FullName
if (!$tool) { $tool = (Get-Command SqlLocalDB.exe -CommandType Application).Source }

function Invoke-StudioLocalDB([string]$Operation) {
    & $tool $Operation $name
    if ($LASTEXITCODE -ne 0) { throw "LocalDB $Operation failed." }
}

if ($Cleanup) {
    if (!(Test-Path -LiteralPath $marker -PathType Leaf)) { return }
    if ([IO.File]::ReadAllText($marker) -ne $stamp) { throw 'Refusing to remove an unrelated instance.' }
    Invoke-StudioLocalDB stop
    Invoke-StudioLocalDB delete
    if (Test-Path -LiteralPath $data) { Remove-Item -LiteralPath $data -Recurse -Force }
    return
}

$instances = @(& $tool info)
if ($LASTEXITCODE -ne 0 -or $instances -contains $name -or
    (Test-Path -LiteralPath $instance) -or (Test-Path -LiteralPath $data)) {
    throw 'A fresh, isolated LocalDB instance is required.'
}
Invoke-StudioLocalDB create
Invoke-StudioLocalDB start
[IO.File]::WriteAllText($marker, $stamp)
New-Item -ItemType Directory -Path $data | Out-Null
$directory = $data.Replace("'", "''")
$connection = [System.Data.SqlClient.SqlConnection]::new(
    "Data Source=(localdb)\$name;Initial Catalog=master;Integrated Security=true;Pooling=false;Connect Timeout=45")
try {
    $connection.Open()
    $cmd = $connection.CreateCommand()
    $cmd.CommandText = "SELECT CAST(SERVERPROPERTY('IsLocalDB') AS int)"
    if ($cmd.ExecuteScalar() -ne 1) { throw 'Expected LocalDB.' }
    foreach ($db in 'eazybusiness', 'Mandant_1', 'Mandant_2') {
        $cmd.CommandText = "CREATE DATABASE [$db] ON PRIMARY (NAME = N'$db', FILENAME = N'$directory\$db.mdf') LOG ON (NAME = N'$($db)_log', FILENAME = N'$directory\$db.ldf')"
        [void]$cmd.ExecuteNonQuery()
        $cmd.CommandText = "CREATE TABLE [$db].dbo.tBenutzer (kBenutzer int PRIMARY KEY, cName nvarchar(80), cLogin nvarchar(80), nAktiv bit NOT NULL)"
        [void]$cmd.ExecuteNonQuery()
    }
    $connection.ChangeDatabase('eazybusiness')
    $cmd.CommandText = @'
-- No local users in the first tenant. A misleading local account in the second.
INSERT INTO [Mandant_2].dbo.tBenutzer VALUES (9,N'Local only',N'local',1);
CREATE TABLE [Mandant_1].dbo.tArtikelBeschreibung (
  kShop int, kSprache int, kPlattform int, cName nvarchar(80), cKurzBeschreibung nvarchar(80),
  cBeschreibung nvarchar(80), cTitleTag nvarchar(80), cMetaDescription nvarchar(80));
SELECT TOP (0) * INTO [Mandant_2].dbo.tArtikelBeschreibung FROM [Mandant_1].dbo.tArtikelBeschreibung;
CREATE TABLE [Mandant_1].dbo.tShop (kShop int PRIMARY KEY, cName nvarchar(80), cServerWeb nvarchar(80));
CREATE TABLE [Mandant_2].dbo.tShop (kShop int PRIMARY KEY, cName nvarchar(80), cServerWeb nvarchar(80));
INSERT INTO [Mandant_1].dbo.tShop VALUES (1,N'Shop A',N'https://a.example');
INSERT INTO [Mandant_2].dbo.tShop VALUES (1,N'Shop B',N'https://b.example');
CREATE TABLE dbo.tMandant (kMandant int PRIMARY KEY, cDB nvarchar(128));
CREATE TABLE dbo.tBenutzerFirma (kBenutzer int, kMandant int, kFirma int);
INSERT INTO dbo.tMandant VALUES (1,N'eazybusiness'), (42,N'Mandant_1'), (17,N'Mandant_2');
INSERT INTO dbo.tBenutzer VALUES (7,N'Test 7',N'ci7',1), (8,N'',N'ci8',1),
                                (9,N'Test 9',N'ci9',1), (10,N'Test 10',N'ci10',0);
INSERT INTO dbo.tBenutzerFirma VALUES (7,1,1), (8,1,1), (7,42,1), (7,42,2), (8,17,1), (10,42,1);
'@
    [void]$cmd.ExecuteNonQuery()
    Write-Host 'LocalDB test data ready. Two shop tenants, one central user directory.'
} finally {
    if ($cmd) { $cmd.Dispose() }
    $connection.Dispose()
}
