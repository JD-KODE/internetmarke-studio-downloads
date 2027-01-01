[Setup]
AppId=Heimatkraft.Shopstudio
AppName=Heimatkraft Shopstudio
SetupIconFile=assets\shopstudio.ico
AppVersion=0.41.0
AppVerName=Heimatkraft Shopstudio 0.41.0
AppPublisher=Dimitri Ruppel
AppSupportURL=https://heimatkraft.de/internetmarke-studio/shopstudio-dokumentation.html#support
VersionInfoCompany=Dimitri Ruppel
VersionInfoDescription=Heimatkraft Shopstudio 0.41.0 · Windows-Setup
VersionInfoVersion=0.41.0.0
WizardStyle=modern
WizardSmallImageFile=installer\shopstudio-setup.png
WizardSizePercent=120,120
LicenseFile=dist\Heimatkraft-Shopstudio\recht\Nutzungsbedingungen.txt
InfoBeforeFile=dist\Heimatkraft-Shopstudio\recht\Datenschutz.txt
DefaultDirName={localappdata}\Programs\Heimatkraft Shopstudio
DefaultGroupName=Heimatkraft Shopstudio
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
SetupMutex=Heimatkraft.Shopstudio.PrivateUpdate400
UsePreviousAppDir=yes
DisableDirPage=auto
UninstallLogMode=append
CloseApplications=no
RestartApplications=no
OutputDir=output
OutputBaseFilename=Heimatkraft-Shopstudio-Setup-0.41.0
Compression=lzma2/ultra64
SolidCompression=yes
UninstallDisplayIcon={app}\Heimatkraft-Shopstudio.exe
[Languages]
Name: "german"; MessagesFile: "compiler:Languages\German.isl"
[Messages]
WizardLicense=Nutzungsbedingungen
LicenseLabel=Heimatkraft Shopstudio für Windows
LicenseLabel3=Bitte lies die Nutzungsbedingungen und bestätige deine Auswahl.
WizardInfoBefore=Datenschutz
InfoBeforeLabel=So verarbeitet Shopstudio deine Daten.
InfoBeforeClickLabel=Im nächsten Schritt entscheidest du über die freiwillige Nutzungsstatistik.
SelectDirBrowseLabel=Mit „Durchsuchen“ kannst du den Installationsordner ändern.
SelectStartMenuFolderBrowseLabel=Mit „Durchsuchen“ kannst du den Startmenü-Ordner ändern.
ReadyLabel1=Shopstudio 0.41.0 für diesen PC einrichten
ReadyLabel2a=Bestehende Shops, Einstellungen und Entwürfe bleiben erhalten.
ReadyLabel2b=Klicke zum Fortfahren auf „Installieren“.
WizardInstalling=Shopstudio wird installiert
InstallingLabel=Bitte warte, während die Programmdateien eingerichtet werden.
FinishedHeadingLabel=Shopstudio ist installiert
FinishedLabel=Du kannst Shopstudio jetzt starten oder später im Startmenü öffnen.
FinishedLabelNoIcons=Du kannst Shopstudio jetzt starten.
[Files]
Source: "installer\versandstudio.bmp"; Flags: dontcopy
Source: "dist\Heimatkraft-Shopstudio\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
[Icons]
Name: "{group}\Heimatkraft Shopstudio"; Filename: "{app}\Heimatkraft-Shopstudio.exe"
Name: "{userdesktop}\Heimatkraft Shopstudio"; Filename: "{app}\Heimatkraft-Shopstudio.exe"

[Run]
#include "output/compact380.iss"
Filename: "{app}\Heimatkraft-Shopstudio.exe"; Description: "Shopstudio jetzt öffnen"; Flags: postinstall nowait skipifsilent

[UninstallDelete]
Type: files; Name: "{localappdata}\Heimatkraft\Shopstudio\Nutzungsstatistik\Setup-v1.txt"

[Code]
// The two optional choices are deliberately independent. No extra setup in unattended mode.
const
  UninstallPath = 'Software\Microsoft\Windows\CurrentVersion\Uninstall\Heimatkraft.Shopstudio';
  Registration = 'Software\Microsoft\Windows\CurrentVersion\Uninstall\Heimatkraft.Shopstudio_is1';
  CloseHint = 'Bitte speichere deine Änderungen und schließe Shopstudio. Starte die Installation anschließend erneut.';
  ShippingReg = 'Software\Microsoft\Windows\CurrentVersion\Uninstall\{A15D17A4-9FD7-4F76-9A80-92F1B7DFB3E0}_is1';
  ShippingFile = 'Heimatkraft-Versandstudio-Setup-1.0.39.exe';
  ShippingUrl = 'https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/v1.0.39/';
  ShippingDigest = '2416d292c1878e59cfc2488eac0e44e432e6e8d742311a8211c6f323ddaddde6';

var
  ProfileLock: Integer;
  UsagePage, ShippingPage: TWizardPage;
  YesUsage, NoUsage, KeepUsage: TNewRadioButton;
  Shipping: TNewCheckBox;
  Download: TDownloadWizardPage;
  DeliveryNote: String;
  UsageSeen, ShippingSeen, PathStatusLogged: Boolean;

function OpenLock(Name: String; Access, Sharing, Security, Disposition, Flags, Template: Cardinal): Integer;
  external 'CreateFileW@kernel32.dll stdcall';
function ReleaseLock(Handle: Integer): Boolean;
  external 'CloseHandle@kernel32.dll stdcall';

procedure UnlockProfile;
begin
  if (ProfileLock <> 0) and (ProfileLock <> -1) then ReleaseLock(ProfileLock);
  ProfileLock := 0;
end;

function HasShippingAt(Root: Integer): Boolean;
var
  Folder: String;
begin
  Result := False;
  if RegQueryStringValue(Root, ShippingReg, 'InstallLocation', Folder) then
    if (Length(Folder) > 2) and (Copy(Folder, 2, 2) = ':\') then
      Result := FileExists(AddBackslash(Folder) + 'InternetmarkeStudio.exe');
end;

function ShippingInstalled: Boolean;
begin
  Result := FileExists(ExpandConstant('{localappdata}\Programs\InternetmarkeStudio\InternetmarkeStudio.exe'))
    or HasShippingAt(HKCU32) or HasShippingAt(HKLM32);
  if IsWin64 and not Result then
    Result := HasShippingAt(HKCU64) or HasShippingAt(HKLM64);
end;

function Paragraph(Area: TWinControl; X, Y, W: Integer; S: String; Heading: Boolean): Integer;
var
  L: TNewStaticText;
begin
  L := TNewStaticText.Create(WizardForm);
  L.Parent := Area;
  L.AutoSize := False;
  L.WordWrap := True;
  L.ShowAccelChar := False;
  L.SetBounds(X, Y, W, ScaleY(18));
  if Heading then begin
    L.Font.Style := [fsBold];
    L.Font.Size := 13;
    L.Font.Color := $00574710;
  end;
  L.Caption := S;
  L.AdjustHeight;
  Result := Y + L.Height;
end;

function OptionAt(S: String; Y: Integer): TNewRadioButton;
begin
  Result := TNewRadioButton.Create(WizardForm);
  Result.Parent := UsagePage.Surface;
  Result.SetBounds(0, Y, UsagePage.SurfaceWidth, ScaleY(23));
  Result.Caption := S;
end;

procedure ShippingArt(Area: TWinControl; X, Y, Size: Integer);
var
  Pic: TBitmapImage;
begin
  Pic := TBitmapImage.Create(WizardForm);
  Pic.Parent := Area;
  Pic.Bitmap.LoadFromFile(ExpandConstant('{tmp}\versandstudio.bmp'));
  Pic.Stretch := True;
  Pic.SetBounds(X, Y, Size, Size);
end;

procedure InitializeWizard;
var
  Y, W, Side, X, H: Integer;
  Existing: Boolean;
begin
  { Existing installations may have a versioned folder. Keep the registered
    location, but never present it as the version being unpacked. }
  WizardForm.FilenameLabel.Visible := False;
  if WizardSilent then Exit;
  ExtractTemporaryFile('versandstudio.bmp');
  UsagePage := CreateCustomPage(wpInfoBefore, 'Nutzungsstatistik',
    'Freiwillig für Shopstudio. Deine Wahl hat keinen Einfluss auf die Lizenz.');
  W := UsagePage.SurfaceWidth;
  Y := Paragraph(UsagePage.Surface, 0, 0, W, 'Möchtest du die Nutzung melden?', True);
  Y := Paragraph(UsagePage.Surface, 0, Y + ScaleY(9), W,
    'Damit wir aktive Händlerprofile zählen können, erhält Heimatkraft bei Nutzung höchstens einmal täglich Programm, Version, Lizenzstatus und eine zufällige Kennung. Bei einem Abo kommt ein Prüfwert des Firmenschlüssels hinzu.', False);
  Y := Paragraph(UsagePage.Surface, 0, Y + ScaleY(6), W,
    'Keine Artikel-, Kunden- oder Versanddaten. Die Wahl gilt nur für das beim nächsten Start aktive Händlerprofil.', False);
  Y := Y + ScaleY(12);
  KeepUsage := OptionAt('Bisherige Einstellung beibehalten', Y);
  Existing := FileExists(ExpandConstant('{localappdata}\Heimatkraft\Shopstudio\shopstudio.db'))
    or DirExists(ExpandConstant('{localappdata}\Heimatkraft\Shopstudio\Nutzungsstatistik'));
  KeepUsage.Visible := Existing;
  if Existing then Y := Y + ScaleY(24);
  NoUsage := OptionAt('Nein, keine Nutzung melden', Y);
  YesUsage := OptionAt('Ja, Nutzung melden', Y + ScaleY(24));
  if Existing then KeepUsage.Checked := True else NoUsage.Checked := True;
  Paragraph(UsagePage.Surface, 0, Y + ScaleY(60), W,
    'Du kannst deine Einwilligung jederzeit unter Einstellungen → Datenschutz widerrufen.', False);

  ShippingPage := CreateCustomPage(UsagePage.ID, 'Versandstudio',
    'Optional für Windows  ·  In der gemeinsamen Firmenlizenz enthalten');
  W := ShippingPage.SurfaceWidth;
  Side := ScaleX(156);
  X := Side + ScaleX(21);
  ShippingArt(ShippingPage.Surface, 0, 0, Side);
  Y := Paragraph(ShippingPage.Surface, X, ScaleY(3), W-X, 'Vom Auftrag zum Paket', True);
  Y := Paragraph(ShippingPage.Surface, X, Y + ScaleY(9), W-X,
    'Lieferscheine aus JTL-Wawi laden, DHL-Pakete und Internetmarken frankieren und Versandetiketten drucken.', False);
  Y := Paragraph(ShippingPage.Surface, X, Y + ScaleY(9), W-X,
    '100 reguläre Labels pro Firma und Monat ohne Abo. Porto zahlst du separat.', False);
  if Y < Side then Y := Side;
  Shipping := TNewCheckBox.Create(WizardForm);
  Shipping.Parent := ShippingPage.Surface;
  Shipping.SetBounds(0, Y + ScaleY(13), W, ScaleY(24));
  Shipping.Font.Style := [fsBold];
  Shipping.Checked := False;
  Shipping.Enabled := not ShippingInstalled;
  if Shipping.Enabled then begin
    Shipping.Caption := 'Versandstudio mitinstallieren';
    Paragraph(ShippingPage.Surface, 0, Y + ScaleY(42), W,
      'Zusätzlicher Download von GitHub. Danach öffnet sich der eigene Installationsassistent. Es wird kein Abo abgeschlossen.', False);
  end else begin
    Shipping.Caption := 'Versandstudio ist bereits installiert';
    Paragraph(ShippingPage.Surface, 0, Y + ScaleY(42), W,
      'Deine Installation bleibt erhalten. Updates findest du direkt in Versandstudio.', False);
  end;
  Download := CreateDownloadPage('Versandstudio', 'Das Setup wird heruntergeladen und geprüft.', nil);
  Download.ShowBaseNameInsteadOfUrl := True;

  Y := WizardForm.ProgressGauge.Top + WizardForm.ProgressGauge.Height + ScaleY(22);
  H := WizardForm.InstallingPage.ClientHeight - Y - ScaleY(4);
  if H > ScaleX(126) then H := ScaleX(126);
  if H >= ScaleX(90) then begin
    ShippingArt(WizardForm.InstallingPage, 0, Y, H);
    X := H + ScaleX(20);
    Y := Paragraph(WizardForm.InstallingPage, X, Y + ScaleY(9), W-X, 'Heimatkraft Versandstudio', True);
    Paragraph(WizardForm.InstallingPage, X, Y + ScaleY(8), W-X,
      'DHL und Internetmarke direkt am Packtisch. Deine Versanddaten kommen aus JTL-Wawi.', False);
  end;
end;

procedure Note(S: String);
begin
  if DeliveryNote <> '' then DeliveryNote := DeliveryNote + ' ';
  DeliveryNote := DeliveryNote + S;
end;

procedure CurInstallProgressChanged(CurProgress, MaxProgress: Integer);
begin
  WizardForm.FilenameLabel.Visible := False;
  if not PathStatusLogged and (CurProgress > 0) and (CurProgress < MaxProgress)
    and not WizardForm.FilenameLabel.Visible then begin
    Log('Shopstudio extraction active - file path hidden');
    PathStatusLogged := True;
  end;
end;

procedure CurPageChanged(CurPageID: Integer);
begin
  if CurPageID = wpInstalling then WizardForm.FilenameLabel.Visible := False;
  if WizardSilent then Exit;
  if CurPageID = UsagePage.ID then UsageSeen := True;
  if CurPageID = ShippingPage.ID then ShippingSeen := True;
  if (CurPageID = wpFinished) and (DeliveryNote <> '') then begin
    WizardForm.FinishedLabel.Caption := 'Shopstudio ist installiert.' + #13#10 + DeliveryNote;
    WizardForm.FinishedLabel.AdjustHeight;
  end;
end;

function UpdateReadyMemo(Space, NewLine, MemoUserInfoInfo, MemoDirInfo, MemoTypeInfo,
  MemoComponentsInfo, MemoGroupInfo, MemoTasksInfo: String): String;
begin
  if RegKeyExists(HKCU, Registration) then
    Result := 'Installationsort' + NewLine + Space + 'Bisheriger Shopstudio-Ordner'
  else Result := MemoDirInfo;
  if MemoGroupInfo <> '' then Result := Result + NewLine + NewLine + MemoGroupInfo;
  if WizardSilent then Exit;
  Result := Result + NewLine + NewLine + 'Nutzungsstatistik' + NewLine + Space;
  if YesUsage.Checked then Result := Result + 'Nutzung melden'
  else if NoUsage.Checked then Result := Result + 'Keine Nutzung melden'
  else Result := Result + 'Bisherige Einstellung beibehalten';
  Result := Result + NewLine + NewLine + 'Versandstudio' + NewLine + Space;
  if not Shipping.Enabled then Result := Result + 'Bereits installiert'
  else if Shipping.Checked then Result := Result + 'Herunterladen und Einrichtung öffnen'
  else Result := Result + 'Nicht mitinstallieren';
end;

procedure StoreUsageChoice;
var
  Dir, Value: String;
begin
  if not UsageSeen then Exit;
  Dir := ExpandConstant('{localappdata}\Heimatkraft\Shopstudio\Nutzungsstatistik');
  if YesUsage.Checked then Value := 'shop-v1-enable'
  else if NoUsage.Checked then Value := 'shop-v1-disable'
  else Exit;
  if not ForceDirectories(Dir) or not SaveStringToFile(Dir + '\Setup-v1.txt', Value, False) then
    Note('Bitte die Nutzungsstatistik unter Einstellungen → Datenschutz prüfen.');
end;

procedure StartShipping;
var
  SetupPath: String;
  Code: Integer;
begin
  if not ShippingSeen then Exit;
  if not Shipping.Enabled or not Shipping.Checked or ShippingInstalled then Exit;
  SetupPath := ExpandConstant('{tmp}\') + ShippingFile;
  try
    Download.Clear;
    Download.Add(ShippingUrl + ShippingFile, ShippingFile, ShippingDigest);
    Download.Show;
    try
      Download.Download;
    finally
      Download.Hide;
    end;
    if CompareText(GetSHA256OfFile(SetupPath), ShippingDigest) <> 0 then begin
      Note('Versandstudio konnte nicht geprüft werden. Bitte separat herunterladen.');
      Exit;
    end;
    if ShippingInstalled then Exit;
    WizardForm.StatusLabel.Caption := 'Bitte schließe die Einrichtung von Versandstudio ab.';
    WizardForm.FilenameLabel.Caption := '';
    if not Exec(SetupPath, '/CURRENTUSER /NORESTART', '', SW_SHOWNORMAL, ewWaitUntilTerminated, Code) then
      Note('Versandstudio konnte nicht starten. Bitte separat installieren.')
    else if Code <> 0 then Note('Die Einrichtung von Versandstudio wurde nicht abgeschlossen.');
  except
    Note('Versandstudio wurde nicht installiert. Den Download findest du auf heimatkraft.de.');
  end;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep <> ssPostInstall then Exit;
  UnlockProfile;
  if WizardSilent then Exit;
  StoreUsageChoice;
  StartShipping;
end;

function CompatibleVersion(Version: String): Boolean;
var
  I, Dot, Part, Minor, Fix, Suffix: Integer;
  Chunk: String;
begin
  Result := False;
  Minor := 0;
  Fix := 0;
  Suffix := 0;
  for I := 1 to 4 do begin
    Dot := Pos('.', Version);
    if Dot = 0 then begin
      Chunk := Version;
      Version := '';
    end else begin
      Chunk := Copy(Version, 1, Dot - 1);
      Delete(Version, 1, Dot);
      if Version = '' then Exit;
    end;
    Part := StrToIntDef(Chunk, -1);
    if Part < 0 then Exit;
    if (I = 1) and (Part <> 0) then Exit;
    if I = 2 then Minor := Part;
    if I = 3 then Fix := Part;
    if I = 4 then Suffix := Part;
    if (Version = '') and (I >= 3) then Break;
  end;
  if Version <> '' then Exit;
  Result := (Minor < 41) or ((Minor = 41) and (Fix = 0) and (Suffix = 0));
end;

function HasContents(Root: String): Boolean;
var
  Found: TFindRec;
begin
  Result := False;
  if FindFirst(Root + '*', Found) then begin
    try
      repeat
        if (Found.Name <> '.') and (Found.Name <> '..') then begin
          Result := True;
          Break;
        end;
      until not FindNext(Found);
    finally
      FindClose(Found);
    end;
  end;
end;

function AtTestLocation(Root, Id: String): Boolean;
var
  Location: String;
begin
  Result := False;
  if RegQueryStringValue(HKCU, UninstallPath + '.Private' + Id + '_is1', 'InstallLocation', Location) then
    if Location <> '' then Result := Pos(Lowercase(AddBackslash(Location)), Lowercase(Root)) = 1;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  Root, Registered, Version, LockName: String;
begin
  UnlockProfile;
  Root := AddBackslash(ExpandConstant('{app}'));
  Result := 'Der Testordner ist für die separate Testversion reserviert. Bitte verwende den regulären Installationsordner.';
  if (Pos('\heimatkraft shopstudio test ', Lowercase(Root)) > 0) or
     AtTestLocation(Root, '0372') or AtTestLocation(Root, '0380') or AtTestLocation(Root, '0400') or
     FileExists(Root + 'Privattest-0400.txt') or FileExists(Root + 'Uninstall-Test.exe') then Exit;

  if RegKeyExists(HKCU, Registration) then begin
    Result := 'Shopstudio ist bereits installiert. Bitte verwende den bisherigen Installationsordner.';
    if not RegQueryStringValue(HKCU, Registration, 'InstallLocation', Registered) then Exit;
    if (Registered = '') or (CompareText(Root, AddBackslash(Registered)) <> 0) then Exit;
    Result := 'Die installierte Version ist neuer oder kann nicht erkannt werden. Die Installation bleibt unverändert.';
    if not RegQueryStringValue(HKCU, Registration, 'DisplayVersion', Version) then Exit;
    if not CompatibleVersion(Version) then Exit;
    if HasContents(Root) then begin
      Result := 'Die bisherige Installation ist unvollständig. Bitte prüfe den Programmordner.';
      if not FileExists(Root + 'Heimatkraft-Shopstudio.exe') or
         not FileExists(Root + '_internal\README.md') or
         not FileExists(Root + 'unins000.exe') then Exit;
    end;
  end else begin
    Result := 'Dieser Ordner ist bereits belegt. Bitte wähle für Shopstudio einen leeren Ordner.';
    if HasContents(Root) then Exit;
  end;
  LockName := ExpandConstant('{localappdata}\Heimatkraft\Shopstudio\app.lock');
  if FileExists(LockName) then begin
    { Generic read, exclusive access, OPEN_EXISTING. Never create or write profile files. }
    ProfileLock := OpenLock(LockName, $80000000, 0, 0, 3, 0, 0);
    if ProfileLock = -1 then begin
      Result := CloseHint;
      Exit;
    end;
  end;
  Result := '';
end;

procedure DeinitializeSetup;
begin
  UnlockProfile;
end;
