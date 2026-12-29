# Heimatkraft für JTL-Händler

Zwei Windows-Programme für die Arbeit mit JTL-Wawi und JTL-Shop. Beide Setups sind ohne GitHub-Konto verfügbar. Du kannst jedes Programm einzeln installieren.

| Programm | Windows 10 oder 11 · 64 Bit | Hilfe |
| --- | --- | --- |
| **Shopstudio** – Artikel und Varianten prüfen, KI-Vorschläge vergleichen, Bilder und Newsletter bearbeiten | [Shopstudio 0.39.1 herunterladen](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/shopstudio-v0.39.1/Heimatkraft-Shopstudio-Setup-0.39.1.exe) | [Handbuch](https://heimatkraft.de/internetmarke-studio/shopstudio-dokumentation.html) · [Änderungen und SHA-256](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/tag/shopstudio-v0.39.1) |
| **Versandstudio** – Lieferscheine laden, Internetmarken und DHL-Labels drucken und Sendungen verfolgen | [Versandstudio 1.0.39 herunterladen](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/v1.0.39/Heimatkraft-Versandstudio-Setup-1.0.39.exe) | [Handbuch](https://heimatkraft.de/internetmarke-studio/dokumentation.html) · [Änderungen und SHA-256](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/tag/v1.0.39) |

> [!IMPORTANT]
> Ist die **Versandautomatik im Echtbetrieb** aktiviert, kann sie nach dem Neustart wieder kostenpflichtige Sendungen buchen und Labels drucken. Schalte sie vor dem Update aus, wenn du das vermeiden möchtest. Sichere vor einer Aktualisierung deine Daten.

## Installation von Versandstudio

**Neu in Versandstudio 1.0.39** · Versandstudio prüft die Postnummer für Packstationen, Postfilialen und DHL Paketshops vor dem Kauf. Für den [DHL-Dateiaustausch am Packtisch](Versanddatenimport.md) reicht ein Hauptordner. Der Briefimport kann Straße und Hausnummer aus getrennten Spalten übernehmen.

**Neu in beiden Programmen** · Das Headset bei **Hilfe & Support** zeigt offene Anfragen und neue Antworten. Melde dein Problem direkt im Programm, füge auf Wunsch einen geprüften Screenshot hinzu und schwärze vorher vertrauliche Stellen. Die KI-Analyse ist für jede Nachricht freiwillig. Antworten findest du unter **Meine Anfragen**. [Anleitung für Shopstudio](https://heimatkraft.de/internetmarke-studio/shopstudio-dokumentation.html#support) · [Anleitung für Versandstudio](https://heimatkraft.de/internetmarke-studio/dokumentation.html#support)

Bei der Installation und beim Update kannst du die [Nutzungsstatistik](https://heimatkraft.de/internetmarke-studio/datenschutz.html#nutzungsstatistik) und die zusätzliche Installation von Shopstudio getrennt wählen. Im Versandarchiv erreichst du alle Spalten über die waagerechte Bildlaufleiste. Im gemeinsamen Archiv zeigt **Details** oder **F2** die vollständigen Angaben zum ausgewählten Beleg.

Unter **Versand** kannst du lieferbare Aufträge ohne Lieferschein lokal archivieren. Über **Archivierte Aufträge → Auftrag einblenden** holst du sie zurück. Spätere Lieferscheine bleiben sichtbar. Im Startfenster der Automatik bestimmst du mit **Letzten Status beim Neustart übernehmen**, ob sie beim nächsten Start an, pausiert oder aus ist.

### Versand direkt an JTL melden

Für Internetmarke und DHL Paket Deutschland findest du [„Versand direkt an JTL melden“](https://heimatkraft.de/internetmarke-studio/dokumentation.html#direkte-rueckmeldung) an der Versandart. Eine kompatible lokale JTL-Wawi übernimmt die Nummer und schließt den Versand ohne CSV-Dateien oder Netzwerkordner ab.

1. Öffne in Schritt 5 des Assistenten **Versandarten & Rückmeldung** oder **Einstellungen → JTL-Wawi → JTL-Versandarten**.
2. Ordne der Versandart einen Tarif oder DHL Paket Deutschland zu. Wähle **Für die Automatik freigeben** und für den ersten Versand **Offene Lieferscheine**. Die Meldung erklärt, wann du den Kauf bestätigst.
3. Prüfe **Versand direkt an JTL melden**. Bei einer neuen Zuordnung kann der Schalter nach erfolgreicher Prüfung bereits an sein. Klicke auf **Änderungen speichern**. Die Automatik bleibt aus. Bestehende Zuordnungen bleiben beim Update erhalten.

Bei **Offene Lieferscheine** bestätigst du jeden Kauf selbst. Die direkte Übergabe gilt hier für einen gepackten Brief oder ein DHL-Paket je Lieferschein. Ohne direkte DHL-Rückmeldung schließt du den Versand nach Kontrolle der Sendungsnummer selbst in JTL ab.

Bei **Am Packtisch** bucht die Live-Automatik neue passende Sendungen ohne Rückfrage. Unter **DHL · Erweitert** kannst du [mehrere Pakete je Lieferschein](https://heimatkraft.de/internetmarke-studio/dokumentation.html#mehrere-pakete) freigeben. Lege alle Pakete vor dem Versandabschluss an. Jedes Paket erhält ein eigenes kostenpflichtiges Label und eine eigene Sendungsnummer.

Im [Marken-Shop](https://heimatkraft.de/internetmarke-studio/dokumentation.html#markenshop) bleiben deine Skalierung und der Schutz vor abgeschnittenen Druckinhalten erhalten. Überflüssige weiße Ränder werden bei Bedarf entfernt. Prüfe nach einem Abbruch den vorhandenen Kauf im Archiv, bevor du erneut Porto buchst.

Im Reiter **Versand** wählst du bei JTL direkt die Betriebsart für Internetmarken, DHL Paket Deutschland und DHL Kleinpaket. Eine Grafik zeigt, wann Porto gebucht wird. Eigene Regeln je Versandart bleiben bestehen.

Die [Druckereinrichtung](https://heimatkraft.de/internetmarke-studio/dokumentation.html#drucker) führt für Internetmarke und DHL Paket durch „Drucker & Papier“, „Layout“ und „Druckprobe“. Versandstudio druckt das vollständige DHL-Etikett aus der PDF-Datei unabhängig von deinen Briefmarkenvorlagen. Stelle das Papierformat auch im Windows-Treiber ein, besonders bei A4 und eigenen Maßen.

Im [Layout-Editor](https://heimatkraft.de/internetmarke-studio/dokumentation.html#layout) kannst du die Briefmarke skalieren und den Matrixcode separat verschieben, auch auf Etiketten mit Empfängeradresse. Deine Vorlagen bleiben je Drucker und Etikettenformat erhalten. Wir empfehlen Originalgröße und eine kostenlose Druckprobe. Nach Änderungen ist die maschinelle Lesbarkeit nicht garantiert.

Unter **Einstellungen → Datenschutz** kannst du freiwillig an der [Nutzungsstatistik](https://heimatkraft.de/internetmarke-studio/datenschutz.html#nutzungsstatistik) teilnehmen. Bei der Erstinstallation ist die Statistik aus. Bei Updates ist **Bisherige Einstellung beibehalten** vorausgewählt. Du kannst deine Wahl jederzeit ändern.

[JTL-Versandarten](https://heimatkraft.de/internetmarke-studio/dokumentation.html#versandarten) zeigt zunächst die aktiven eigenen Versandarten. Inaktive kannst du einblenden. Ohne Zuordnung bleiben die Versandarten von Portokäufen ausgenommen. Mit der Suche und der manuellen Tarifwahl ordnest du auch Versandarten ohne Vorschlag zu. Seit 1.0.22 gibt es außerdem die [Warensendung bis 1.000 g](https://heimatkraft.de/internetmarke-studio/dokumentation.html#warensendung) und die Vorlage [DYMO Shipping 99014](https://heimatkraft.de/internetmarke-studio/dokumentation.html#dymo-99014).

Bei zusätzlichen JTL-Mandanten wie **Mandant_1** lädt Versandstudio die zugeordneten Benutzer aus **eazybusiness**. Als Versanddatenbank bleibt dein Mandant ausgewählt. [Hilfe zur Benutzerauswahl](https://heimatkraft.de/internetmarke-studio/dokumentation.html#benutzerschluessel)

Über [Versand → Zusammenfassen](https://heimatkraft.de/internetmarke-studio/dokumentation.html#zusammenfassen) kannst du mehrere passende Lieferscheine mit einem DHL-Etikett oder einer Internetmarke versenden. Auch bei eingeschalteter Automatik entscheidest du vor dem Kauf. Lade alle beteiligten Lieferscheine vor der ersten Buchung.

Im [Windows-Setup](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/v1.0.39/Heimatkraft-Versandstudio-Setup-1.0.39.exe) bestätigst du die Nutzungsbedingungen und die Kenntnisnahme der Datenschutzhinweise getrennt. Vor der Installation kannst du **Shopstudio mitinstallieren** wählen. Nur dann startet der zusätzliche Download der aktuellen öffentlichen Shopstudio-Version. Am Ende kannst du Versandstudio auf Wunsch öffnen. Der Shopstudio-Assistent öffnet sich erst nach der Dateiprüfung. Sobald Versandstudio die Installation erkennt, kannst du den Banner ausblenden und unter **Einstellungen → Hilfe & Updates** wieder einblenden.

[Einrichtung und Aktualisierung](INSTALLATION.md) · [Versionshinweise](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/tag/v1.0.39)

## Was kostet die Nutzung?

- **Shopstudio** ist bis einschließlich **31. Dezember 2026** vollständig ohne Lizenzgebühr nutzbar. Ab **1. Januar 2027** bleibt [Basis](https://heimatkraft.de/internetmarke-studio/lizenz.html#shopstudio-tarife) für einen aktiven Shop je Händler kostenlos. Pro Kalendermonat sind 20 unterschiedliche KI-Artikel, Alt-Texte für 30 Bilder, 5 Bildoptimierungen und 2 KI-Newsletter je Händlerprofil und Windows-Benutzer auf dem PC enthalten. Online-KI kann separat kosten. Lokale Qwen-Modelle werden separat installiert.
- **Shopstudio Pro** hebt diese Monatsgrenzen auf und enthält unter anderem mehrere Shops, Serienbearbeitung, Schreiben in JTL-Wawi, Ameise-Export, Newsletterversand an Kunden und automatische Backups.

- **Versandstudio** umfasst ohne Abo 100 reguläre Versandlabels oder Internetmarken pro Firma und Kalendermonat. Käufe im Marken-Shop zählen nicht mit. Porto und Versandkosten fallen separat an.
- **Eine Firmenlizenz** für 9,90 € netto monatlich zuzüglich Umsatzsteuer gilt für beide Programme und alle Arbeitsplätze der Firma. Bestehende Abos und Dauerlizenzen gelten weiter. Durch Download oder Update entsteht kein Abo.

[Produktübersicht](https://heimatkraft.de/internetmarke-studio/) · [Downloads](https://heimatkraft.de/internetmarke-studio/downloads.html) · [Lizenz und Preise](https://heimatkraft.de/internetmarke-studio/lizenz.html) · [Hilfe](https://heimatkraft.de/internetmarke-studio/hilfe.html)

Heimatkraft ist ein unabhängiges Angebot für Unternehmen. JTL, Deutsche Post und DHL sind keine Herausgeber dieser Programme. Der Quellcode bleibt privat.

---

<details>
<summary>Archiv · Internetmarke Studio bis 0.23.18</summary>

**Historischer Stand.** Die folgenden Angaben zu Preisen, Funktionen und Installation beziehen sich ausschließlich auf frühe Betaversionen. Für die aktuellen Programme gelten die Angaben oben.

### Internetmarke Studio

**Kostenlose Windows-App · öffentliche Beta 0.23.18**

1. **JTL direkt:** offene Lieferscheine ohne CSV laden; nach „Ausführen“ in Wawi die aktuelle Versandart prüfen.
2. **Automatik:** Internetmarken kaufen, optional drucken und die Markennummer an Wawi zurückmelden – auch im Hintergrund.
3. **Marken-Shop:** Einzelmarken und Warenkorb, „Kaufen & drucken“ oder „Nur kaufen“.
4. **Archiv & Drucklayout:** Marken finden, Nummern kopieren, Wawi-Status sehen und eigene Etiketten gestalten.
5. **Porto automatisch aufladen – BETA:** optionaler Guthabengrenzwert und Aufladebetrag per SEPA-Lastschrift.

### Neu in 0.23.18

- Kompakte Statusleiste für **JTL-ERP, Post, Drucker und Updates**, ohne doppelte Routinemeldungen. Details beim Darüberfahren, Einstellungen per Klick.
- Konkrete Hinweise direkt in der Sendungszeile mit passender Aktion per Doppelklick.
- Übersichtliche Versandarten-Zuordnung: **Internetmarke, DHL (extern), Andere**. Neue, noch nicht zugeordnete Versandarten stehen zuerst und bleiben gespeichert.
- **Portokasse aufladen** neben Aktualisieren; **Sendungen laden** neben **Sendungsdetails** unter der Liste.
- Kauf- und Archivsperren bleiben erhalten. Kauf und Druck erfolgen weiterhin erst nach Wawi-Freigabe.

### Neu in 0.23.17

- Status direkt in der Spalte **Wawi-Status**, ohne zusätzliche Filter- oder Aktionsleiste.
- Hinweise per Doppelklick; Aktionen per Rechtsklick auf die Sendung.
- Ältere Archivkäufe mit Prüfhinweis werden nicht mehr zusätzlich im Versand angezeigt. Archivdaten und Kaufsperren bleiben erhalten.
- Prüfhinweise verändern den gespeicherten Wawi-Datenstand nicht mehr.

### Neu in 0.23.16

- Einzelne problematische Sendungen werden zur Prüfung zurückgestellt; andere gültige, von Wawi freigegebene Sendungen laufen weiter.
- Sendungsstatus **Wartet auf Wawi**, **In Bearbeitung** und **Bitte prüfen**; ab 0.23.17 direkt in der Sendungszeile.
- Archiv mit drei Hauptaktionen: **Marke stornieren**, **Marke drucken**, **Sendung löschen**. Weitere Funktionen per Rechtsklick, Details per Doppelklick. Bestehende Schutzregeln für Kauf und Löschen bleiben erhalten.
- Markenkauf, Druckübergabe und Wawi-Rückmeldung getrennt sichtbar.
- Erkannte Updates bleiben deutlich in der Statusleiste sichtbar.
- Kürzerer Einrichtungsassistent und neuer Schalter **Porto automatisch aufladen AN/AUS · BETA** direkt im Versand. Beim Aktivieren Guthabengrenze, Betrag und wiederholte Lastschrift bestätigen.

### Neu in 0.23.15

- Vollständige Namen werden auch in nur einem Namensfeld akzeptiert und unverändert übernommen.
- Gültige Namens- und Adresskorrekturen aus Wawi werden beim Ausführen übernommen. Paketzuordnung und Schutz vor Doppelkauf bleiben bestehen.
- Adresshinweise benennen das fehlende oder ungültige Feld.
- **Ignorieren und weitermachen:** Betroffene Sendungen für diese Sitzung ohne Kauf und Druck auslassen. Die übrigen freigegebenen Sendungen können nach Aktivierung der Automatik weiterlaufen. Geänderte Daten und ein Neustart führen zu einer erneuten Prüfung.

### Neu in 0.23.14

- Offene Lieferscheine bleiben sichtbar, wenn andere Sendungen eine Prüfung benötigen. Hinweise nennen den Lieferschein und den Grund; unklare Freigaben berechtigen nicht zum Kauf.
- Kompakte Statusleiste unten mit farbigem Moduspunkt und Text.
- **Portoaufladung BETA:** Einstellungen → Post-Zugang → Aufladeeinstellungen. Standardmäßig aus; pro Post-Konto aktivierbar. Beispiel: unter 10 € um 50 € aufladen.
- Die Versandautomatik wartet bei fehlendem Guthaben und prüft jede Minute erneut. Vor dem Fortsetzen werden Sendung und Guthaben erneut geprüft.
- Unklare Aufladungen sperren weitere automatische Abbuchungen auch nach Neustart, bis der Ausgang in der Portokasse geprüft und die Sperre bewusst aufgehoben wurde.

Ein gültiges SEPA-Mandat in der Portokasse ist erforderlich. PayPal-Aufladung nur über die Post-Webseite. Automatisches Aufladen läuft nur bei geöffneter App, auch im Hintergrund, und nicht im Testlauf. Echte Lastschriften wurden im Entwicklungstest nicht ausgeführt. Vorhandene unklare Kaufversuche werden nicht pauschal erneut gekauft.

### Hinweise zum Ablauf

Studio muss den offenen Lieferschein zuvor erfasst haben. Die Versandart wird erst nach „Ausführen“ ausgewertet und über eine einmalige Zuordnung dem Portoprodukt zugewiesen. CSV bleibt als Alternative verfügbar. Die JTL-Anbindung verarbeitet eindeutig zuordenbare Lieferscheine mit genau einem Paket. Sie ergänzt die Sendungsnummer per SQL; sie löst keinen vollständigen Versandabschluss über jtlCore.dll und keine erneute Plattformmeldung aus. Den eigenen Wawi-/Plattformablauf prüfen.

DHL und andere Anbieter können unter **Wawi & Versandquelle → Versandarten → DHL (extern) oder Andere** ausgeschlossen werden. Sie werden nach erkannter Wawi-Freigabe ohne Internetmarkenkauf archiviert. Es werden keine DHL-Etiketten erstellt.

### Update

Daten sichern → Studio vollständig beenden, auch neben der Windows-Uhr → Setup über die vorhandene Installation installieren → ersten Ablauf kontrolliert prüfen. Kein separates Python nötig.

Automatisierte Tests sowie Windows-Installation und Programmstart erfolgreich geprüft. Keine echten Käufe, Lastschriften oder physischen Ausdrucke im Entwicklungstest.

Öffentliche Beta, Nutzung auf eigene Verantwortung; gesetzliche Ansprüche bleiben unberührt. Software kostenlos, Porto kostenpflichtig. Freigegebene Live-Automatik kauft ohne Einzelrückfrage. „Druck übergeben“ bestätigt die Windows-Übergabe, nicht den Papierausdruck. Installer unsigniert. Unabhängiges Projekt, kein offizielles Produkt von JTL, DHL oder Deutsche Post.

Dieses Repository enthält Downloads und Dokumentation. **Der Quellcode bleibt privat.**

</details>
