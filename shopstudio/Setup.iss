[Setup]
AppId=Heimatkraft.Shopstudio
AppName=Heimatkraft Shopstudio
SetupIconFile=assets\shopstudio.ico
AppVersion=0.37.1
AppVerName=Heimatkraft Shopstudio 0.37.1
AppPublisher=Dimitri Ruppel
AppSupportURL=mailto:info@heimatkraft.de
VersionInfoCompany=Dimitri Ruppel
VersionInfoDescription=Heimatkraft Shopstudio für Windows
VersionInfoVersion=0.37.1.0
WizardStyle=modern
LicenseFile=recht\Nutzungsbedingungen.txt
InfoBeforeFile=recht\Datenschutz.txt
DefaultDirName={localappdata}\Programs\Heimatkraft Shopstudio
DefaultGroupName=Heimatkraft Shopstudio
PrivilegesRequired=lowest
OutputDir=output
OutputBaseFilename=Heimatkraft-Shopstudio-Setup-0.37.1
Compression=lzma2
SolidCompression=yes
UninstallDisplayIcon={app}\Heimatkraft-Shopstudio.exe
[Languages]
Name: "german"; MessagesFile: "compiler:Languages\German.isl"
[Files]
Source: "dist\Heimatkraft-Shopstudio\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
Source: "Beispiel.csv"; DestDir: "{app}"
[Icons]
Name: "{group}\Heimatkraft Shopstudio"; Filename: "{app}\Heimatkraft-Shopstudio.exe"
Name: "{userdesktop}\Heimatkraft Shopstudio"; Filename: "{app}\Heimatkraft-Shopstudio.exe"

[Run]
Filename: "{app}\Heimatkraft-Shopstudio.exe"; Description: "Shopstudio jetzt öffnen"; Flags: postinstall nowait skipifsilent

[InstallDelete]
Type: files; Name: "{app}\leistung\node.exe"; Check: HasOldMeter
Type: files; Name: "{app}\leistung\NODE-LICENSE.txt"; Check: HasOldMeter
Type: filesandordirs; Name: "{app}\leistung\node_modules"; Check: HasOldMeter
Type: dirifempty; Name: "{app}\leistung"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\assets\OFL.txt"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\assets\instrument-serif.woff"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\assets\kaffee-original.png"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\assets\kaffee.webp"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\assets\shopstudio.png"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\editor.css"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\editor.js"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\index.html"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\merchant.css"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\model.js"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\operations.js"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\shop.css"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\shop.html"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\shop.js"; Check: HasOldApp
Type: files; Name: "{app}\_internal\design_web\studio.css"; Check: HasOldApp
Type: dirifempty; Name: "{app}\_internal\design_web\assets"; Check: HasOldApp
Type: dirifempty; Name: "{app}\_internal\design_web"; Check: HasOldApp

[Code]
function HasOldApp: Boolean;
begin
  Result := FileExists(ExpandConstant('{app}\Heimatkraft-Shopstudio.exe'));
end;

function HasOldMeter: Boolean;
begin
  Result := HasOldApp and FileExists(ExpandConstant('{app}\leistung\node_modules\lighthouse\package.json'));
end;
