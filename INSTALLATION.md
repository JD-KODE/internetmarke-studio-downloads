# Heimatkraft Versandstudio 1.0.25 für Windows

## Vor einem Update

Sichere deine Daten. **Schalte die Versandautomatik im Echtbetrieb vor dem Update aus, wenn du nach dem nächsten Start keine kostenpflichtigen Buchungen auslösen möchtest.** Warte laufende Vorgänge ab und beende Versandstudio über das Symbol neben der Windows-Uhr. Das Schließen des Fensters allein kann die App im Hintergrund weiterlaufen lassen.

## Installieren

1. Lade [Heimatkraft-Versandstudio-Setup-1.0.25.exe](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/v1.0.25/Heimatkraft-Versandstudio-Setup-1.0.25.exe) im Windows-Konto des Packplatzes herunter. Du kannst den SHA-256-Wert mit [SHA256.txt](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/v1.0.25/SHA256.txt) vergleichen. Bei Abweichungen die Datei nicht starten.
2. Installiere das Update in den bisherigen Programmordner. Die Nutzungsbedingungen und die Datenschutzhinweise erscheinen auf eigenen Seiten. Du findest die Texte später unter **Einstellungen → Hilfe & Updates → Anbieter & Rechtliches → Softwaredokumente**.
3. Am Ende kannst du **Versandstudio jetzt starten** und **Shopstudio herunterladen und installieren** unabhängig voneinander wählen. Beide Optionen sind zunächst ausgeschaltet. Eine vorhandene Shopstudio-Installation bleibt erhalten.
4. Bei Auswahl des zusätzlichen Downloads prüft Versandstudio Größe und SHA-256 der öffentlichen Shopstudio-Version 0.36.3. Shopstudio führt dich durch einen eigenen Assistenten. Wenn du dort abbrichst, bleibt Versandstudio installiert.

Wenn du die private Testversion 1.0.19 genutzt hast, schließe sie vor der Installation. Wähle den regulären Programmordner und öffne danach die Verknüpfung **Heimatkraft Versandstudio** ohne den Zusatz „Test“. Beide Versionen greifen im selben Windows-Konto auf gemeinsame Einstellungen und das Versandarchiv zu.

## Freiwillige Nutzungsstatistik

Die Statistik ist auch nach einem Update standardmäßig aus. Die Kenntnisnahme der Datenschutzhinweise im Setup ist keine Einwilligung in die Statistik. Unter **Einstellungen → Datenschutz** kannst du die Teilnahme für diesen Arbeitsplatz ein- und ausschalten. Ohne Teilnahme stehen dir die gleichen Funktionen und Kontingente zur Verfügung. [Was wird erfasst?](https://heimatkraft.de/internetmarke-studio/datenschutz.html#nutzungsstatistik)

## JTL-Verbindung nach dem Update prüfen

Im Fenster **JTL verbinden** siehst du ab 1.0.20 die Versionsnummer von Versandstudio. Die frühere Anzeige 0.6.1 gehörte zum Verbindungsassistenten.

Wähle in Schritt 3 immer die Datenbank, aus der du versendest. Für zusätzliche JTL-Mandanten wie **Mandant_1** lädt Versandstudio ab 1.0.21 die aktiven, zugeordneten Wawi-Benutzer aus **eazybusiness** auf derselben SQL-Instanz. Lieferscheine und Rückmeldungen bleiben in **Mandant_1**.

Bei einer vorhandenen Verbindung zu einem Zusatzmandanten wähle den Benutzer einmal erneut aus. Klicke auf **Wawi-Benutzer neu laden** und wähle deinen Benutzer aus der neuen Liste. Klicke auf **Weiter**. Nach erfolgreicher Prüfung kannst du die Verbindung speichern.

Falls die Liste leer bleibt, prüfe die [Firmenzuordnung in JTL-Wawi](https://heimatkraft.de/internetmarke-studio/dokumentation.html#benutzerschluessel) und die Leserechte des SQL-Zugangs für die zentrale Benutzerverwaltung.

## Wann soll Porto gebucht werden?

Bei **JTL direkt** gilt die Auswahl im Reiter **Versand** für Internetmarke, DHL Paket Deutschland und DHL Kleinpaket. Die Automatik startest du separat. Ein Wechsel der Vorgabe stoppt die Automatik. Prüfe vor dem Start die Ausnahmen.

- **Nach Freigabe in JTL** wartet auf den Versandabschluss in JTL.
- **Jeden Kauf bestätigen** zeigt dir die Sendung, bevor du sie buchst. Du siehst bei Internetmarken den Betrag und bei DHL Produkt, Gewicht und den Hinweis auf deinen Vertragspreis.
- **Automatisch am Packtisch** bucht geeignete neue offene Lieferscheine nach dem Start ohne Einzelbestätigung. Bereits offene Pakete bleiben ausgenommen.

Bei offenen Lieferscheinen brauchst du für Internetmarken den [JTL-Versanddatenimport](Versanddatenimport.md). Bei DHL wird die Sendungsnummer in das vorhandene offene Paket eingetragen. Den Versandstatus setzt du in JTL. Beim Wechsel von der Testversion 1.0.24 prüfe die bisherigen Regeln einmal, bevor du den automatischen Kauf für DHL startest.

## JTL-Versandarten und Internetmarken

Unter **Einstellungen → JTL-Wawi → JTL-Versandarten** kannst du die aktiven eigenen Versandarten neu laden. Suche nach dem Namen, wähle den Dienstleister **Internetmarke** und dann den Tarif. Vorschläge kannst du einzeln übernehmen. Aktiviere **Für die Automatik freigeben** nur für die gewünschten Versandarten und wähle **Änderungen speichern**. Unzugeordnete Versandarten lösen keine Käufe aus.

Die **Warensendung** für Deutschland bis 1.000 g findest du dort und im Marken-Shop. Bei JTL muss das Gewicht einschließlich Verpackung hinterlegt sein. [Hinweise zur Warensendung](https://heimatkraft.de/internetmarke-studio/dokumentation.html#warensendung)

Wähle für den **DYMO LabelWriter 450** die Vorlage **Shipping 99014**. Das Etikett ist im Querformat 100,8 × 54 mm groß. Der Treiber kann die lange Seite auf 101 mm runden. [Neutrale Druckprobe und Kalibrierung](https://heimatkraft.de/internetmarke-studio/dokumentation.html#dymo-99014)

Unter **Einstellungen → Versandautomatik** kannst du die Empfängeradresse für Internetmarken einschalten. Im Layout-Editor wählst du **Nur Briefmarke** oder **Briefmarke mit Empfängeradresse**. Verschiebe die Elemente mit der Maus und teste die Positionen über **Kostenlose Druckprobe**. Ein Etikett mit 90 × 29 mm ist zu klein für beides.

## Fortschritt bei Updates

Öffne **Einstellungen → Hilfe & Updates → Software-Updates** und wähle **Nach Updates suchen**. Wenn eine neue Version verfügbar ist, wähle **Herunterladen und installieren** und bestätige den Download.

Seit Version 1.0.18 erscheint der Fortschritt in der Fenstermitte. Bei einem Update aus Version 1.0.17 oder älter siehst du noch die bisherige Anzeige.

- Beim Verbindungsaufbau siehst du, wie lange du schon wartest.
- Beim Download erscheinen der Fortschrittsbalken, der Prozentwert und die geladenen Megabyte.
- Nach dem Download sichert Versandstudio ausgewählte Einstellungen, prüft die Datei erneut und öffnet den Installationsassistenten. Warte, bis er erscheint.

Auch beim optionalen Download von Shopstudio im Windows-Setup siehst du den Fortschritt.

## Lieferscheine zusammenfassen

Lade vor der ersten Buchung alle betreffenden Lieferscheine über **Versand → JTL-Sendungen prüfen**. Bei gleicher Lieferadresse, demselben Empfänger und passender Versandart kannst du einen Beleg auswählen und **Zusammenfassen** öffnen. Bei **Nach Freigabe in JTL** gibst du die Lieferscheine in JTL-Wawi frei. Die Automatik fragt vor dem gemeinsamen Versand nach. Fehlt noch eine Freigabe, kannst du darauf warten.

Prüfe das Gesamtgewicht mit Verpackung und die Maße. Wähle bei Internetmarken das passende Briefformat. Mit **Zusammen versenden** verwendest du ein Etikett für alle angezeigten Belege. **Später** und Schließen vertagen die Entscheidung. Der [Abschnitt im Handbuch](https://heimatkraft.de/internetmarke-studio/dokumentation.html#zusammenfassen) erklärt den Ablauf für DHL und Internetmarken.

## Einrichtung und Hilfe

Nutze für eine neue Installation den Einrichtungsassistenten und prüfe vor der ersten echten Sendung Drucker, Zugang und Versandart. Du kannst den Shopstudio-Banner nach der Installation von Shopstudio ausblenden und unter **Einstellungen → Hilfe & Updates** wieder einblenden.

[Einrichtungsanleitung](https://heimatkraft.de/internetmarke-studio/dokumentation.html#einrichten) · [Updates und Sicherungen](https://heimatkraft.de/internetmarke-studio/dokumentation.html#updates) · [Alle Versionshinweise](https://heimatkraft.de/internetmarke-studio/neu.html)

---

<details>
<summary>Archiv · Anleitung für Internetmarke Studio 0.23.15</summary>

# Internetmarke Studio 0.23.15 – Einrichtung und Update

## 1. Installieren
[Aktuelles Windows-Setup](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/latest) öffnen. Unter **Assets** die **Internetmarke-Studio-Setup-0.23.15.exe** herunterladen und starten. Kein Python und keine BAT-Datei nötig. Der Installer ist noch unsigniert; Quelle prüfen und den Windows-Schutz nicht generell abschalten.

**Update:** Studio- und Wawi-Daten sichern. Studio vollständig über das Symbol neben der Windows-Uhr → **Beenden** schließen. Laufenden Vorgang abwarten. Setup über die vorhandene Installation installieren; Datenordner nicht löschen.

## 2. Post verbinden
API Key, API Secret, Portokasse-E-Mail und Passwort im Assistenten eingeben. Freigeschalteter Post-API-Zugang und Freigabe der Geschäftsanwendung in der Portokasse sind nötig. Anmeldung kauft kein Porto. Zugang optional mit Windows-Benutzerschutz speichern; auf einem anderen PC neu eingeben.

## 3. Versandquelle wählen
**JTL direkt:** Wawi-Installation, SQL-Verbindung, Datenbank und Benutzer im Assistenten einrichten. Studio muss die offenen Lieferscheine zuerst anzeigen. Erst beim anschließenden „Ausführen“ mit „als versendet setzen“ in Wawi wird die aktuelle Versandart ausgewertet. Unter **Versand → Weitere Aktionen → Automatik-Einstellungen → Wawi & Versandquelle** bzw. **Einstellungen → Versand & Betrieb → Wawi & Versandquelle** die Versandarten einmalig zuordnen. Ohne Zuordnung wartet die Sendung.
Die Rückmeldung ergänzt die Markennummer als Sendungsnummer. Sie löst keine erneute Plattformmeldung und keinen vollständigen Versandabschluss über jtlCore.dll aus. Den Wawi-/Plattformablauf separat prüfen.

**CSV alternativ:** CSV-Export in Wawi einrichten, denselben Ordner in Studio auswählen und Spalten zuordnen. [Beispieldatei](Beispiel-JTL.csv). Der zusätzliche CSV-Reiter lässt sich in den Einstellungen einblenden.

**Nur Marken kaufen:** Dafür reicht der Marken-Shop; kein Lieferschein und keine CSV nötig.

## 4. Drucker und Layout
**Drucklayout → Drucker einrichten** öffnen: Windows-Drucker, Papier und passende Vorlage wählen. Im Windows-Treiber dieselbe Größe/Ausrichtung einstellen, keine Seitenanpassung. Kostenlose neutrale Druckprobe und Kalibrierung durchführen. Danach unter **Layout bearbeiten** Marke, Adresse oder Logo anordnen. Vorlage am eigenen Drucker testen; sie installiert keinen Treiber.

## 5. Automatik kontrolliert testen
Zunächst Testlauf und Druckprobe verwenden. Der Testlauf kauft und druckt in der Versandautomatik nichts; er gilt nicht für ausdrückliche Einzelkäufe im Marken-Shop.

Nach abgeschlossener Einrichtung und Post-Anmeldung kann die Automatik beim Start im gespeicherten Test-/Echtmodus anlaufen. Im Echtbetrieb kauft sie freigegebene Sendungen kostenpflichtig ohne Einzelrückfrage. Sofortdruck wird beim Einschalten standardmäßig aktiviert, kann aber ausgeschaltet werden. Ausgabenlimit optional.

Bei JTL erst prüfen, dass der offene Lieferschein in Studio erfasst ist, dann in Wawi „Ausführen“. Nach Kauf Ausdruck, Archiv und Wawi-Sendungsnummer kontrollieren. Nur eine Studio-Instanz für dieselben Sendungen verwenden. Hintergrundbetrieb benötigt laufenden PC und angemeldeten Windows-Benutzer; kein Windows-Dienst.

## 6. Automatische Portoaufladung – BETA
**Einstellungen → Post-Zugang → Aufladeeinstellungen**:
1. Gültiges SEPA-Mandat in der Portokasse hinterlegen.
2. Guthabengrenze und Aufladebetrag wählen, z. B. unter 10 € um 50 €.
3. Funktion aktivieren und Lastschrift beim Speichern bestätigen.

Standardmäßig aus, kontogebunden, nur bei laufender App und nicht im Testlauf. Der Aufladebetrag muss mindestens der Guthabengrenze entsprechen. Wiederholte Aufladungen sind möglich, wenn das Guthaben nach erfolgreicher Aufladung erneut unter die Grenze fällt.

Die Versandautomatik wartet bei fehlendem Guthaben und prüft jede Minute erneut. Nach ausreichender Aufladung werden Sendung, Freigabe und Kaufstatus erneut geprüft. Nur ausdrücklich wegen Guthaben wartende Vorgänge vor dem Kaufaufruf dürfen automatisch fortgesetzt werden; alte unklare Käufe nicht blind erneut kaufen.

**Unklare Aufladung:** Kein automatischer Wiederholungsauftrag. Umsatz in der Portokasse prüfen; erst danach unter Aufladeeinstellungen die Sperre bewusst aufheben. PayPal-Aufladung erfolgt über die Post-Webseite. Die SEPA-Funktion wurde mit simulierten Antworten geprüft, noch nicht mit einer echten Lastschrift im Entwicklungstest.

## 7. Datenschutz und Hilfe
Unter **Einstellungen → Datenschutz** Aufbewahrung und Sicherung festlegen. CSV, Kundendaten, Markendateien und Sicherungen haben getrennte Optionen. Vor Aktivierung die Löschvorschau prüfen. Aktivierte Fristen beginnen nach erfolgreicher Druckübergabe; 0 Tage kann Dateien vor dem tatsächlichen Papierausdruck entfernen.

Bei Fehlern zuerst Archiv und Windows-Druckwarteschlange prüfen. Kein erneuter Kauf einer bereits gekauften oder unklaren Marke. Für Rückmeldungen App-/Windows-/Wawi-Version und Ablauf nennen; keine Passwörter, Kundenadressen oder scannbaren Marken veröffentlichen.

Öffentliche Beta auf eigene Verantwortung; gesetzliche Ansprüche bleiben unberührt. Software kostenlos, Porto kostenpflichtig. Kein offizielles Produkt von JTL oder Deutsche Post.

</details>
