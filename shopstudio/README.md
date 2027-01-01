# Heimatkraft Shopstudio für Windows

[Shopstudio 0.41.0 für Windows herunterladen](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/shopstudio-v0.41.0/Heimatkraft-Shopstudio-Setup-0.41.0.exe) · [SHA-256](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/shopstudio-v0.41.0/Heimatkraft-Shopstudio-Setup-0.41.0.sha256)

## Neu in 0.41.0

- KI-Entwürfe für Artikel und Alt-Texte in der Vorschau prüfen und gesammelt übernehmen.
- Änderungen auf einen Shop begrenzen oder die Wawi-Standardtexte bearbeiten.
- Netto und Brutto in der Verkaufsanalyse umschalten. Ältere Berichte einmal über **Aus Wawi laden** aktualisieren.
- Unter **Firmenlizenz** einen weiteren PC mit derselben Wawi nach Codevergleich freigeben.

## Hilfe & Support

Unten links kannst du in jedem Bereich eine Anfrage senden. Das Support-Symbol zeigt dir laufende Anfragen und neue Antworten. Unter **Meine Anfragen** kannst du etwas ergänzen, das Problem als gelöst markieren, es erneut öffnen oder die Anfrage löschen.

Wenn du ein Bild anhängst, prüfe die Vorschau und schwärze vertrauliche Stellen mit der Maus. Bitte sende keine Kundendaten, Zugangsdaten oder Schlüssel.

Ob OpenAI die jeweilige Nachricht mit den gewählten Anhängen analysieren darf, entscheidest du bei jeder Nachricht selbst. Der Support ist auch ohne KI-Freigabe verfügbar und benötigt keinen eigenen API-Schlüssel. In Basis und Pro bleibt dein KI-Kontingent für Shopaufgaben unberührt.

## Basis und Pro ab 1. Januar 2027

Ohne aktive Lizenz verwendet Shopstudio automatisch **Basis**. Es entsteht kein Abo. Bestehende Firmen- und Dauerlizenzen schalten **Pro** frei.

| Funktion | Basis · kostenlos | Pro |
| --- | --- | --- |
| Shops je Händler | 1 aktiv | mehrere |
| Artikel einlesen, Shop scannen, Texte bearbeiten, Verlauf und Programmupdates | enthalten | enthalten |
| KI je Kalendermonat | 20 Artikel, 30 Bilder mit Alt-Text, 5 Bildoptimierungen, 2 KI-Newsletter | ohne diese Grenzen |
| Newsletter gestalten und an die Testadresse schicken | enthalten | enthalten |
| In JTL-Wawi schreiben, Ameise-Export, Varianten und Stapelbearbeitung | – | enthalten |
| Kundenversand und automatische Rabattcodes | – | enthalten |
| Shop- und Plugin-Updates prüfen | enthalten | enthalten |
| Shop- und Plugin-Updates installieren, Urlaub, automatische Sicherungen | – | enthalten |

Die Zähler gelten je Händlerprofil auf diesem PC im jeweiligen Windows-Benutzerkonto. Jeder Artikel und jedes Bild für Alt-Texte zählen nur einmal im Monat. Klicke auf den Tarif in der Statusleiste, um die verbleibenden Mengen zu sehen.

**Pro** kostet 9,90 € netto pro Firma und Monat zuzüglich Umsatzsteuer und enthält auch Versandstudio. Ein vorhandener Firmenschlüssel reicht. [Alle Leistungen vergleichen](https://heimatkraft.de/internetmarke-studio/lizenz.html#shopstudio-tarife)

**KI einrichten**

Wähle unter **Einstellungen → KI-Anbindung** pro Shop ein Modell aus. Für **GPT-6 Luna** und **Claude Haiku 5.5** benötigst du einen eigenen API-Schlüssel. Bei diesen Anbietern können Nutzungskosten anfallen.

Für lokale KI öffne **PC-Details** und prüfe den freien Arbeitsspeicher und den freien Platz auf dem Laufwerk. Wähle **Qwen 3.5 4B** (etwa 3,3 GB) oder **Qwen 3.5 9B** (etwa 6,6 GB) und dann **Lokal einrichten**. Shopstudio erkennt Ollama oder bietet die separate Einrichtung an (zusätzlich etwa 2,1 GB Download). Ein Beispielartikel zeigt dir die Antwortzeit. Shopstudio wechselt bei einem Fehler nicht selbstständig zu einem Cloud-Anbieter.

Die Dialoge folgen dem hellen oder dunklen Design von Shopstudio. Lange Hinweise lassen sich scrollen. Beim Wechsel zwischen Arbeitsbereichen aktualisiert Shopstudio weniger Bedienelemente.

Bei einer privaten Testversion verwende bitte den regulären Windows-Download. Deine bisherigen Support-Tests bleiben vom öffentlichen Support getrennt.

**Shop-Wartung**

Unter [Shop-Wartung → Übersicht](https://heimatkraft.de/internetmarke-studio/shopstudio-dokumentation.html#wartung) zeigen dir vier Karten den Stand von JTL-Shop, Plugins, Backups und Urlaub. Von dort kannst du zum Beispiel direkt die Plugins prüfen oder deine Sicherungen öffnen.

Du kannst das Menü weiter nutzen, während Shopstudio nach Programm- oder Plugin-Updates sucht. Die automatische Bereinigung alter Installationsdateien läuft ebenfalls im Hintergrund. Hinweise dazu erscheinen in der Statusleiste.

**Plugins prüfen und aktualisieren**

Öffne **Shop-Wartung → Plugin-Manager** und wähle **Updates prüfen**. **Aktivierung** zeigt, ob das Plugin aktiv ist. Unter **Status** siehst du beispielsweise **Aktuell**, **Kein Update gemeldet** oder **Update verfügbar**. Du kannst einzelne Plugins oder mehrere Updates installieren. Shopstudio prüft danach die Version und die Aktivierung erneut.

Unter **Automatik & Backup** legst du pro Shop fest, welche Plugins Shopstudio automatisch aktualisieren darf. Automatische Installation, Plesk-Backup und die zusätzliche Freigabe für Zahlungsplugins sind zunächst ausgeschaltet. [Plugin-Updates einrichten](https://heimatkraft.de/internetmarke-studio/shopstudio-dokumentation.html#plugin-updates)

**Artikel, Newsletter und Shopadresse**

Bei einem abweichenden Alt-Text kannst du das Bild und den Artikel für den nächsten Wawi-Abgleich vormerken. Unter **Shopabgleich prüfen** siehst du offene Artikel und die letzte verfügbare Worker-Meldung. Die Fensterhilfe versucht, den manuellen Abgleich in der lokal geöffneten Wawi aufzurufen. Prüfe den Mandanten und bestätige den Abgleich in Wawi. [Anleitung](https://heimatkraft.de/internetmarke-studio/shopstudio-dokumentation.html#shopabgleich)

Im Newsletter wählst du Produkte und Empfänger aus, bearbeitest den Entwurf und prüfst den Versand. Die Ansichten **Mit Abo**, **Alle Kontakte** und **Ausgewählt** zeigen dir jeweils die Anzahl der Empfänger. Änderungen an der Auswahl, am Inhalt oder am Termin erfordern vor der Freigabe eine neue Testmail.

Bei einer Weiterleitung mit oder ohne www kannst du die Shopadresse im bestehenden Profil korrigieren. Fehlt bei einem Artikel der KI-Vorschlag für die Beschreibung, findest du den Grund in den Prüfhinweisen und kannst nur dieses Feld neu anfordern.

**Optionaler Prüfbrowser**

Für den Käufertest kannst du Edge, Chrome oder den vorhandenen Prüfbrowser verwenden. Falls keiner davon verfügbar ist, entpacke das [Zusatzpaket](https://github.com/JD-KODE/internetmarke-studio-downloads/releases/download/shopstudio-v0.41.0/Heimatkraft-Shopstudio-Pruefbrowser-0.41.0.zip) und kopiere den Ordner **pruefbrowser** neben die Programmdatei. Die Shopanmeldung verwendet Microsoft WebView2.

**Optionen bei der Installation**

Die Auswahl zur Statistik gilt nur für das beim nächsten Start aktive Händlerprofil. Bei einer Neuinstallation ist die Statistik aus. Bei Updates kannst du deine Wahl beibehalten.

Wähle **Versandstudio mitinstallieren**, wenn du auch DHL-Etiketten und Internetmarken drucken möchtest. Das Setup lädt Versandstudio getrennt herunter, prüft die Datei und startet den eigenen Installationsassistenten. Eine vorhandene Installation bleibt unverändert. Durch die Installation entsteht kein Abo.

**Freiwillige Nutzungsstatistik**

Unter **Einstellungen → Datenschutz** kannst du für das aktuelle Händlerprofil freiwillig eine tägliche Nutzungsmeldung erlauben und die Einwilligung dort jederzeit widerrufen. Er ist zunächst ausgeschaltet. Funktionen, Lizenz und Kosten bleiben unabhängig von deiner Wahl gleich. [Datenschutz](https://heimatkraft.de/internetmarke-studio/datenschutz.html#nutzungsstatistik)

**JTL-Wawi**

Unter **JTL-Wawi** wählst du den Mandanten deines Shops, zum Beispiel **Mandant_1**. Die aktiven Benutzer dieses Mandanten lädt Shopstudio aus **eazybusiness**. Artikel und Shopdaten bleiben im ausgewählten Mandanten. Bei einer bisherigen Fehlermeldung klicke in Schritt 3 auf **Wawi-Benutzer neu laden**, wähle den Benutzer aus und speichere die geprüfte Verbindung. [Anleitung für mehrere Mandanten](https://heimatkraft.de/internetmarke-studio/shopstudio-dokumentation.html#wawi-mandanten)

**Weitere Funktionen**

Vaterartikel sind neben der Artikelnummer farbig gekennzeichnet. Die Zahl zeigt, wie viele Kinderartikel im gewählten Shop sichtbar sind. Unter **Artikelbilder** wechselst du mit **Vorheriger Artikel** und **Nächster Artikel** durch die Artikelliste. **Bild mit KI optimieren** findest du unten neben **KI-Vorschlag**.

Unter **Einstellungen → Shopdateien → Zugang** wählst du Protokoll und Verschlüsselung. Shopstudio erkennt den JTL-Shop automatisch. Für FTP mit TLS kannst du **FTP** und **Automatisch** verwenden. Der erste Versuch nutzt explizites TLS auf Port 21. [Dateizugang einrichten](https://heimatkraft.de/internetmarke-studio/shopstudio-dokumentation.html#dateizugang)

Öffne **Newsletter** für die einmalige Einrichtung pro Shop. Shopstudio prüft den Zugang, das Plugin **Heimatkraft Newsletter 1.2.0** und die E-Mail-Einstellungen. Ein bereits übertragenes und verknüpftes Plugin kannst du direkt installieren und aktivieren. Wenn alles bereit ist, öffnet sich die Kampagne. Über **Einrichtung & Status** kannst du Angaben später ändern. Prüfe jede neue Aktion zuerst per Testmail. [Newsletter einrichten](https://heimatkraft.de/internetmarke-studio/shopstudio-dokumentation.html#newsletter)

[Öffentliche Shopstudio-Versionen und Windows-Setup](https://github.com/JD-KODE/internetmarke-studio-downloads/releases?q=shopstudio)

Öffne die neueste Shopstudio-Version und lade unter **Assets** die Datei **Heimatkraft-Shopstudio-Setup-…exe** herunter. Beim Wechsel von einer Pilotversion installierst du das Setup einmal über die vorhandene Installation.

Ab Version 0.16.0 zeigt **Shopstudio-Updates** im Programm neue Versionen an. **Nach Updates suchen** prüft die Verfügbarkeit. **Update installieren** lädt das Setup und prüft die Dateigröße und SHA-256-Prüfsumme. Die automatische Prüfung beim Programmstart kannst du dort ein- und ausschalten.

**Hinweis zum Build**

Für die Installation und das Update verwende das vollständige Setup unter „Releases“. Die Datei mit dem optionalen Prüfbrowser ergänzt die Installation nur für den Käufertest.
