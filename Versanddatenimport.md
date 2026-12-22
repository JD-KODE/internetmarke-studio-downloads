# Versandstudio 1.0.25 · Internetmarken am JTL-Packtisch

Für Internetmarken auf offenen Lieferscheinen braucht Versandstudio einen **JTL-Versanddatenimport**. Pro Kauf entsteht eine CSV-Datei. JTL liest sie ein und setzt den Versandstatus. Versandstudio prüft anschließend lesend, ob das richtige Paket als versendet markiert ist und die übergebene Nummer trägt.

## Betriebsart auswählen

Bei **JTL direkt** gilt die Auswahl im Reiter **Versand** für Internetmarken, DHL Paket Deutschland und DHL Kleinpaket. Wähle **Nach Freigabe in JTL**, **Jeden Kauf bestätigen** oder **Automatisch am Packtisch**. Über **Ausnahmen** siehst du die abweichenden Regeln. Nach dem Wechsel die Automatik bewusst wieder starten.

Für Internetmarken kannst du unter **Einstellungen → Versandautomatik** die Empfängeradresse einschalten. Unter **JTL-Versandarten** lässt sich der Druck je Versandart anpassen. Eine Druckprobe im Layout-Editor verwendet nur Musterdaten und kauft keine Marke.

## Versanddatenimport für Internetmarken einrichten

1. Verbinde die Wawi des Versandmandanten und aktiviere die Rückmeldung. Wähle für den Briefversand den Dienstleister **Internetmarke** und den passenden Tarif.
2. Erstelle in JTL-Wawi unter **Versand → Import- / Exportvorlagen → Versanddaten-Import** eine eigene Vorlage. Lege für diese Wawi einen eigenen Eingangsordner an. Verwende dafür keinen Ordner, aus dem Versandstudio Aufträge einliest.
3. Öffne in Versandstudio unter **Wawi und Versandquelle** den **JTL-Versanddatenimport …**. Aktiviere die CSV-Ausgabe und wähle den Eingangsordner aus. Stelle die Spaltenfolge und die Kopfzeile passend zur JTL-Vorlage ein. Bestätige die Zuordnung und speichere.
4. Beginne mit **Jeden Kauf bestätigen**. Lege in JTL einen offenen Lieferschein mit genau einem Paket an. Prüfe Adresse, Tarif und Betrag vor dem Kauf. Bereits bezahlte Marken kannst du im **Archiv** per Rechtsklick **Einem JTL-Lieferschein zuordnen …**. Verwende nur eine freie Marke, deren Ausdruck für genau diese Sendung bestimmt ist.
5. Prüfe den ersten Import mit **Versand → Lieferscheine → Offen → Versanddaten importieren → Vorschau** in JTL. Wähle die Vorlage und die erzeugte Datei. Importiere nur bei korrekter Zuordnung. Wenn der Arbeitsplatz bereits automatisch importiert, kontrolliere stattdessen das Importprotokoll. Starte keine zweite Einlesung.

### Automatisch in JTL-Packtisch+ einlesen

Verknüpfe in JTL-Wawi unter **Versand → Versandarten** die betreffende Versandart über **Bearbeiten → Verknüpfungen → Export gemäß Exportvorlage** mit der passenden Export- und Importvorlage. Trenne den JTL-Exportordner vom JTL-Importordner. Versandstudio liest offene Lieferscheine direkt aus JTL. Richte keinen zweiten Auftragsimport für dieselben Lieferscheine ein.

Öffne in JTL-Packtisch+ **Einstellungen → Versanddatenaustausch** oder in JTL-Wawi **Versand → Versanddatenaustausch**. Wähle **Anlegen**, die Importvorlage und anschließend den in Versandstudio eingetragenen Ordner. Aktiviere **Automatischer Abgleich aktiv**, wähle **Fertig** und speichere. Teste den Ablauf zunächst mit bestätigtem Einzelkauf und überprüfe in JTL die hinterlegte Nummer.

### Standardformat der CSV

Die Datei verwendet UTF-8 mit BOM und ein Semikolon als Trennzeichen. In der Vorlage wird eine Kopfzeile übersprungen. Reihenfolge und Kopfzeile lassen sich in Versandstudio ändern.

| Spalte | JTL-Feld | Inhalt |
| --- | --- | --- |
| 1 | ID-Nummer | Großes P und interne Paketnummer, beispielsweise P427 |
| 2 | Tracking-Nr. | Tracking-ID der Post, falls vorhanden |

Die Vorlage muss die interne Paketnummer erkennen. Der Dateiname enthält weder Namen noch Adressen. Bei gemeinsamem Versand enthält eine Datei eine Zeile je Paket mit derselben Referenz.

**Ohne Tracking-ID** hält Versandstudio die Rückmeldung standardmäßig an. Im Archiv kannst du die Markennummer für diesen einen Kauf ausdrücklich freigeben. Die globale Freigabe ist optional. Eine Markennummer allein belegt keine Sendungsverfolgung. Prüfe vorab, welche Nummern deine Verkaufsplattform akzeptiert.

## Beim täglichen Versand

- Bei **Automatisch am Packtisch** können nach dem Start für neue, geeignete Lieferscheine kostenpflichtige Käufe ohne Einzelbestätigung erfolgen. Automatischer Portokauf und automatisches Einlesen in JTL sind getrennte Einstellungen. Kläre vorab, ob der Arbeitsplatz die CSV automatisch verarbeitet. Andernfalls bleibt der manuelle Import erforderlich.
- Bei **Nach Freigabe in JTL** bleibt für bereits versendete Briefe die bisherige Rückmeldung voreingestellt. Aktiviere hier die CSV-Ausgabe nur, wenn deine Vorlage auch bereits versendete Pakete verarbeiten kann.
- Ein Druckfehler ändert den bezahlten Kauf nicht. Prüfe Kauf, Druck und JTL-Rückmeldung getrennt. Wenn Porto bereits bezahlt ist, kaufe keine zweite Marke.
- Bei **JTL-Import ausstehend** öffne im Archiv per Rechtsklick **JTL-Import prüfen …**. Prüfe Ordner, Vorlage, Paket und JTL-Importprotokoll. **Erneut abgleichen** liest nur den Status. Eine bereits übergebene oder möglicherweise eingelesene Datei wird nicht erneut erzeugt. Wenn die Vorbereitung vor der Übergabe fehlgeschlagen ist, kannst du nach Behebung **CSV bereitstellen** wählen.
- **Bestätigt** bedeutet, dass Versandstudio den Versandstatus und die Referenz in JTL wiedergefunden hat. Ob eBay, Amazon oder ein Shop die Daten übernommen haben, prüfst du in JTL und auf der jeweiligen Plattform.

## JTL-Anleitungen

- [Versanddatenaustausch in JTL-Packtisch+](https://guide.jtl-software.com/jtl-wawi/jtl-packtisch/versandverwaltung/)
- [Importvorlage einrichten](https://guide.jtl-software.com/jtl-wawi/versand/vorlagen-fuer-versanddatenimport-bearbeiten/)
- [Import mit Vorschau durchführen](https://guide.jtl-software.com/jtl-wawi/versand/versanddatenimport-durchfuehren/)
- [Paketnummer und automatischer Import in JTL-WMS](https://guide.jtl-software.com/jtl-wms/warenausgang/versanddatenexport-in-jtl-wms/)
