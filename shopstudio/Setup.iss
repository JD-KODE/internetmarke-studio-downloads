[Setup]
AppId=Heimatkraft.Shopstudio
AppName=Heimatkraft Shopstudio
SetupIconFile=assets\shopstudio.ico
AppVersion=0.39.1
AppVerName=Heimatkraft Shopstudio 0.39.1
AppPublisher=Dimitri Ruppel
AppSupportURL=mailto:info@heimatkraft.de
VersionInfoCompany=Dimitri Ruppel
VersionInfoDescription=Heimatkraft Shopstudio für Windows
VersionInfoVersion=0.39.1.0
WizardStyle=modern
WizardSmallImageFile=shopstudio-setup.png
WizardSizePercent=120,120
LicenseFile=recht\Nutzungsbedingungen.txt
InfoBeforeFile=recht\Datenschutz.txt
DefaultDirName={localappdata}\Programs\Heimatkraft Shopstudio
DefaultGroupName=Heimatkraft Shopstudio
PrivilegesRequired=lowest
OutputDir=output
OutputBaseFilename=Heimatkraft-Shopstudio-Setup-0.39.1
Compression=lzma2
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
ReadyLabel1=Du kannst Shopstudio jetzt installieren.
ReadyLabel2a=Mit „Zurück“ kannst du deine Auswahl noch ändern.
ReadyLabel2b=Klicke zum Fortfahren auf „Installieren“.
WizardInstalling=Shopstudio wird installiert
InstallingLabel=Bitte warte, während die Programmdateien eingerichtet werden.
FinishedHeadingLabel=Shopstudio ist installiert
FinishedLabel=Du kannst Shopstudio jetzt starten oder später im Startmenü öffnen.
FinishedLabelNoIcons=Du kannst Shopstudio jetzt starten.
[Files]
Source: "versandstudio.bmp"; Flags: dontcopy
Source: "dist\Heimatkraft-Shopstudio\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
Source: "Beispiel.csv"; DestDir: "{app}"
[Icons]
Name: "{group}\Heimatkraft Shopstudio"; Filename: "{app}\Heimatkraft-Shopstudio.exe"
Name: "{userdesktop}\Heimatkraft Shopstudio"; Filename: "{app}\Heimatkraft-Shopstudio.exe"

[Run]
#include "output/compact380.iss"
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

[UninstallDelete]
Type: files; Name: "{localappdata}\Heimatkraft\Shopstudio\Nutzungsstatistik\Setup-v1.txt"

[Code]
// The two optional choices are deliberately independent. No extra setup in unattended mode.
const
  ShippingReg = 'Software\Microsoft\Windows\CurrentVersion\Uninstall\{A15D17A4-9FD7-4F76-9A80-92F1B7DFB3E0}_is1';
  ShippingFile = 'Heimatkraft-Versandstudio-Setup-1.0.38.exe';
  ShippingUrl = 'https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/v1.0.38/';
  ShippingDigest = '594218e8526948a94eb2dcc4c6a229dcc77aa6035f5bef4276b58d94c87b856c';

var
  UsagePage, ShippingPage: TWizardPage;
  YesUsage, NoUsage, KeepUsage: TNewRadioButton;
  Shipping: TNewCheckBox;
  Download: TDownloadWizardPage;
  DeliveryNote: String;
  UsageSeen, ShippingSeen: Boolean;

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
      'Zusätzlicher Download von GitHub (80 MB). Danach öffnet sich der eigene Installationsassistent. Es wird kein Abo abgeschlossen.', False);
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

procedure CurPageChanged(CurPageID: Integer);
begin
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
  Result := MemoDirInfo;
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
  else begin
    if FileExists(Dir + '\Setup-v1.txt') and not DeleteFile(Dir + '\Setup-v1.txt') then
      Note('Bitte die Nutzungsstatistik unter Einstellungen → Datenschutz prüfen.');
    Exit;
  end;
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
  if WizardSilent or (CurStep <> ssPostInstall) then Exit;
  StoreUsageChoice;
  StartShipping;
end;

function HasOldApp: Boolean;
begin
  Result := FileExists(ExpandConstant('{app}\Heimatkraft-Shopstudio.exe'));
end;

function HasOldMeter: Boolean;
begin
  Result := HasOldApp and FileExists(ExpandConstant('{app}\leistung\node_modules\lighthouse\package.json'));
end;
