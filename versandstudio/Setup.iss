[Setup]
AppId={{A15D17A4-9FD7-4F76-9A80-92F1B7DFB3E0}
AppName=Heimatkraft Versandstudio
AppPublisher=Dimitri Ruppel · Heimatkraft
AppPublisherURL=https://heimatkraft.de/internetmarke-studio/impressum.html
AppSupportURL=https://heimatkraft.de/internetmarke-studio/dokumentation.html
AppVersion=1.0.22
DefaultDirName={localappdata}\Programs\InternetmarkeStudio
DefaultGroupName=Heimatkraft Versandstudio
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=output
OutputBaseFilename=Heimatkraft-Versandstudio-Setup-1.0.22
SetupIconFile=app\assets\studio-icon.ico
UninstallDisplayIcon={app}\InternetmarkeStudio.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
LicenseFile=recht\Nutzungsbedingungen.txt
InfoBeforeFile=recht\Datenschutz.txt
DisableFinishedPage=no
DisableProgramGroupPage=yes
CloseApplications=no
RestartApplications=no

[Languages]
Name: "german"; MessagesFile: "compiler:Languages\German.isl"

[Messages]
WizardLicense=Nutzungsbedingungen
LicenseLabel=Bitte lies die Nutzungsbedingungen für Heimatkraft Versandstudio.
LicenseLabel3=Bitte lies die Bedingungen. Du kannst nur fortfahren, wenn du sie akzeptierst.
LicenseAccepted=Ich akzeptiere die Nutzungsbedingungen.
LicenseNotAccepted=Ich akzeptiere die Nutzungsbedingungen nicht.
WizardInfoBefore=Datenschutz
InfoBeforeLabel=Bitte lies die Hinweise zur Datenverarbeitung in Versandstudio.
InfoBeforeClickLabel=Bitte bestätige unten die Kenntnisnahme und klicke auf „Weiter“.
FinishedLabel=Versandstudio ist installiert. Eine aktive DHL-Automatik kann beim Start kostenpflichtige Sendungen buchen. Shopstudio hat einen eigenen Installationsassistenten.

[Tasks]
Name: "desktopicon"; Description: "Desktop-Verknüpfung erstellen"; GroupDescription: "Verknüpfungen:"

[Files]
Source: "recht\*"; DestDir: "{app}\recht"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "dist\InternetmarkeStudio\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "app\Beispiel-JTL.csv"; DestDir: "{app}"; Flags: ignoreversion

Source: "RELEASE-NOTES.txt"; DestDir: "{app}"; DestName: "Versandstudio-Hinweise.txt"; Flags: ignoreversion
Source: "app\Wawi-Import-Anleitung.txt"; DestDir: "{app}"; Flags: ignoreversion

[InstallDelete]
Type: files; Name: "{app}\jtl-bridge\StudioJtlTest.pdb"
Type: files; Name: "{userprograms}\Internetmarke Studio.lnk"
Type: files; Name: "{userdesktop}\Internetmarke Studio für JTL.lnk"

[Icons]
Name: "{userdesktop}\Heimatkraft Versandstudio für JTL"; Filename: "{app}\InternetmarkeStudio.exe"; WorkingDir: "{app}"; Tasks: desktopicon
Name: "{userprograms}\Heimatkraft Versandstudio"; Filename: "{app}\InternetmarkeStudio.exe"; WorkingDir: "{app}"

[Run]
Filename: "{app}\InternetmarkeStudio.exe"; Description: "Versandstudio jetzt starten"; Flags: nowait postinstall skipifsilent unchecked
Filename: "{app}\InternetmarkeStudio.exe"; Parameters: "--install-shopstudio"; Description: "Shopstudio herunterladen und installieren (214 MB)"; Flags: nowait postinstall skipifsilent unchecked; Check: ShopstudioMissing

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueName: "InternetmarkeStudio"; Flags: dontcreatekey uninsdeletevalue

[Code]
var
  PrivacyRead: TNewCheckBox;

procedure InitializeWizard;
begin
  PrivacyRead := TNewCheckBox.Create(WizardForm);
  PrivacyRead.Parent := WizardForm.InfoBeforePage;
  PrivacyRead.Left := WizardForm.InfoBeforeMemo.Left;
  PrivacyRead.Width := WizardForm.InfoBeforeMemo.Width;
  PrivacyRead.Height := ScaleY(22);
  PrivacyRead.Top := WizardForm.InfoBeforeMemo.Top + WizardForm.InfoBeforeMemo.Height - PrivacyRead.Height;
  WizardForm.InfoBeforeMemo.Height := WizardForm.InfoBeforeMemo.Height - PrivacyRead.Height - ScaleY(6);
  PrivacyRead.Caption := 'Ich habe die Datenschutzhinweise zur Kenntnis genommen.';
  PrivacyRead.Checked := False;
end;

function NextButtonClick(CurPageID: Integer): Boolean;
begin
  Result := True;
  if (CurPageID = wpInfoBefore) and not WizardSilent then begin
    Result := PrivacyRead.Checked;
    if not Result then begin
      MsgBox('Bitte bestätige, dass du die Datenschutzhinweise zur Kenntnis genommen hast.', mbInformation, MB_OK);
    end;
  end;
end;

function HasShopstudio(Root: Integer; AppId: String): Boolean;
var
  Folder: String;
begin
  Result := False;
  if RegQueryStringValue(Root, 'Software\Microsoft\Windows\CurrentVersion\Uninstall\' + AppId, 'InstallLocation', Folder) then
    if (Length(Folder) > 2) and (Copy(Folder, 2, 2) = ':\') then
      Result := FileExists(AddBackslash(Folder) + 'Heimatkraft-Shopstudio.exe');
end;

function RegisteredShopstudio(Root: Integer): Boolean;
begin
  Result := HasShopstudio(Root, 'Heimatkraft.Shopstudio_is1') or
            HasShopstudio(Root, 'Heimatkraft.Shopstudio.Test.0.32.0');
end;

function ShopstudioMissing: Boolean;
begin
  Result := not (FileExists(ExpandConstant('{localappdata}\Programs\Heimatkraft Shopstudio\Heimatkraft-Shopstudio.exe')) or
    RegisteredShopstudio(HKCU32) or RegisteredShopstudio(HKCU64) or
    RegisteredShopstudio(HKLM32) or RegisteredShopstudio(HKLM64));
end;

function CreateFileW(lpFileName: String; dwDesiredAccess, dwShareMode, lpSecurityAttributes, dwCreationDisposition, dwFlagsAndAttributes, hTemplateFile: LongWord): THandle;
  external 'CreateFileW@kernel32.dll stdcall';
function CloseHandle(hObject: THandle): Boolean;
  external 'CloseHandle@kernel32.dll stdcall';

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  LockPath, RequestPath: String;
  Handle: THandle;
begin
  Result := '';
  LockPath := ExpandConstant('{localappdata}\MyBeltInternetmarkeDirekt\app.lock');
  RequestPath := ExpandConstant('{localappdata}\MyBeltInternetmarkeDirekt\update-exit.request');
  if FileExists(LockPath) then begin
    Handle := CreateFileW(LockPath, $80000000, 0, 0, 3, 0, 0);
    if Handle = THandle(-1) then begin
      SaveStringToFile(RequestPath, 'setup', False);
      Result := 'Heimatkraft Versandstudio ist noch geöffnet. Ab Version 0.18.1 wird die App automatisch zum sicheren Beenden aufgefordert. Ein laufender Vorgang wird zuerst abgeschlossen.' + #13#10 + #13#10 +
        'Bei älteren Versionen: Rechtsklick auf das App-Symbol neben der Windows-Uhr > Beenden. Das Fenster über X zu schließen reicht nicht.' + #13#10 + #13#10 +
        'Danach erneut auf Weiter klicken. Es wurden noch keine Programmdateien ersetzt.';
      exit;
    end;
    CloseHandle(Handle);
  end;
  DeleteFile(RequestPath);
end;
