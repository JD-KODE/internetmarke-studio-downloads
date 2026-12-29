# Versandstudio 1.0.39 · Versand mit JTL-Wawi und JTL-Packtisch+

Wähle als Versandquelle **JTL direkt**. Versandstudio liest die Sendungen aus dem verbundenen JTL-Mandanten. Das funktioniert auch, wenn der Packtisch an einem anderen PC mit demselben Mandanten arbeitet. Die Kaufbestätigung erscheint am PC mit Versandstudio.

## 1. Die passende Arbeitsweise wählen

Öffne **Einstellungen → JTL-Wawi → JTL-Versandarten**. Wähle die genaue Versandart aus JTL, ordne Dienstleister und Produkt zu und aktiviere **Für die Automatik freigeben**. Verwende pro Versandart nur einen Etikettendienst.

Im Reiter **Versand** gilt die gewählte Arbeitsweise für Internetmarke, DHL Paket Deutschland und DHL Kleinpaket. Prüfe **Ausnahmen**, denn eigene Regeln je Versandart haben Vorrang. Ein Wechsel stoppt die Automatik. Starte sie anschließend bewusst neu.

### Nach Freigabe in JTL

Warte, bis Versandstudio den offenen Lieferschein mit seinem Paket erkannt hat. Setze ihn erst dann in JTL auf **Versendet**. Die laufende Live-Automatik bucht das Porto ohne Einzelbestätigung. Wenn der Packtisch den Beleg zwischen zwei Abfragen anlegt und sofort abschließt, fehlt die vorherige Erkennung. Wähle für diesen Ablauf **Am Packtisch**.

### Offene Lieferscheine

Du prüfst die Sendung vor dem Versandabschluss. Der Lieferschein muss noch offen sein und genau ein Paket haben. Auch ein beim Start bereits offener Beleg kommt infrage. Bestätige den kostenpflichtigen Kauf in Versandstudio. Ist die Sendung beim Prüfen bereits versendet, erfolgt in dieser Arbeitsweise kein Kauf.

- Für **Internetmarke** und **DHL Paket Deutschland** kannst du **Versand direkt an JTL melden** bei der Versandart einschalten. JTL schließt den Versand nach der Übernahme der Nummer ab. Ohne direkten DHL-Abschluss prüfst du die Nummer und schließt selbst in JTL ab.
- Die Prüfung ist kostenlos. Erst beim Speichern wird eine neue Zuordnung aktiv. Zum Wechsel vom bisherigen Dateiaustausch prüfe zunächst offene Vorgänge in den erweiterten Einstellungen.

### Am Packtisch

1. Starte die Automatik in Versandstudio und warte die **erste erfolgreiche JTL-Abfrage** ab.
2. Erstelle erst danach in JTL einen neuen Lieferschein mit genau einem neuen Paket. Die interne Lieferscheinnummer und die interne Paketnummer müssen beide neu sein. Die Sendungsnummer muss noch leer sein.
3. Bei direkter Übergabe lässt du das gepackte Paket offen. Nach zwei unveränderten Prüfungen bucht die Live-Automatik Porto ohne Rückfrage. Ohne direkte Übergabe oder Dateiaustausch wird der Kauf erst durch den Versandabschluss in JTL ausgelöst. Bei aktivem Sofortdruck folgt der Druck.

Ein Auftrag in der Packtischliste oder ein offener Lieferschein allein löst keinen Kauf aus. War der Lieferschein oder das Paket schon vor der ersten Abfrage vorhanden, erfolgt in dieser Arbeitsweise kein nachträglicher Kauf. Prüfe solche Belege zuerst im Archiv und beim Versanddienstleister. Für noch offene, unfrankierte Belege kannst du **Offene Lieferscheine** wählen.

**Für den ersten Test** verwende einen Testbeleg. Der Testlauf in Versandstudio kauft und druckt nichts. Ein Versandabschluss in JTL bleibt wirksam und kann Versandmeldungen auslösen. Wenn JTL schon „Versendet“ zeigt, prüfe trotzdem, ob der Beleg und die Nummer im Archiv vorliegen. Der JTL-Status allein belegt keinen Labelkauf.

## 2. Die Rückmeldung an JTL verstehen

- **DHL Paket Deutschland und DHL Kleinpaket** nutzen die direkte Rückmeldung an das geprüfte JTL-Paket. Für den DHL-Labelkauf brauchst du keinen CSV-Import. Prüfe nach dem Kauf die Sendungsnummer in JTL.
- **Internetmarke direkt** funktioniert für einzelne, gepackte Briefe bei „Offene Lieferscheine“ und „Am Packtisch“. Auf dem Rechner mit Versandstudio muss JTL-Wawi installiert sein. Wähle in JTL „Sendungsdaten-Import“ und „Kein Versanddatenexport“. Wähle unter **JTL-Versandarten** oder im Assistenten unter **Versandarten & Rückmeldung** die Versandart, prüfe **Versand direkt an JTL melden** und speichere. Eine Einschränkung auf einen Benutzer ist optional. Du brauchst keinen Austauschordner.
- JTL erhält die Tracking-ID und das Versanddatum. Bei fehlender Tracking-ID kannst du für den jeweiligen Kauf oder die Versandart die Markennummer als Referenz erlauben. Nach einem unklaren Versuch nur den Status abgleichen.
- Bei **Nach Freigabe in JTL** bleibt der bisherige Ablauf bestehen. Das Paket ist bereits versendet und erhält standardmäßig die Markennummer als Referenz.

Für Internetmarken kannst du unter **Einstellungen → Versandautomatik** die Empfängeradresse einschalten. Unter **JTL-Versandarten** lässt sich der Druck je Versandart anpassen. Eine Druckprobe im Layout-Editor verwendet nur Musterdaten und kauft keine Marke.

### DHL Paket am Packtisch · CSV als Alternative zur direkten Rückmeldung

1. Stoppe die Automatik. Lass die Wawi verbunden. Versandstudio liest die Lieferadresse und Paketdaten weiter direkt aus JTL. Wähle **DHL Paket Deutschland**, **Am Packtisch** und die Freigabe für die Automatik. Dieser Ablauf ist für ein Paket je Lieferschein gedacht.
2. Öffne **Einstellungen → JTL-Wawi → DHL · CSV-Austausch**. Wähle die Versandart und einen eigenen Hauptordner für diese Wawi. Bestätige das Anlegen der Unterordner. Auf zwei PCs brauchst du eine gemeinsame Freigabe. Bereits getrennte Ordner kannst du einzeln zuweisen.
3. Über **Ordner prüfen** testest du den Zugriff. Kopiere beide Pfade in die jeweiligen JTL-Einstellungen. In **JTL-Export** legt JTL je Paket eine eigene CSV ab. Kopiere die Exportvorlage in den Hauptbereich der JTL-Vorlage. Verwende UTF-8 ohne Kopfzeile und eindeutige Dateinamen. Speichere Testdateien immer außerhalb der Austauschordner und schalte die Automatik vor der Prüfung aus. **Beispiel-CSV prüfen** erwartet nur eine Paket-ID wie P4711. Die Prüfung kauft kein Porto.
4. Aus **JTL-Import** liest JTL die Sendungsnummer ein. Wähle UTF-8, Semikolon und 0 Kopfzeilen. Ordne Spalte 1 der **ID-Nummer** und Spalte 2 der **Tracking-Nr.** zu. Verknüpfe beide Vorlagen mit der Versandart. Aktiviere den Sendungsdaten-Import und den automatischen Abgleich auf genau einem PC.
5. Prüfe, dass nur ein Dienst Etiketten für diese Versandart erstellt. Aktiviere CSV und speichere. Ein Wechsel von der direkten Rückmeldung erfordert deine Bestätigung. Teste zuerst im Testlauf. Die Ordnerprüfung bestätigt keinen Import in JTL. Im Live-Betrieb kauft die Automatik ohne weitere Rückfrage.

### Briefversand mit eigener CSV

Im Reiter **CSV-Export** kannst du den Eingangsordner wählen und eine Datei vor dem Import prüfen. Enthält deine Datei eine eigene Spalte für die Hausnummer, weise sie unter **Spalten zuordnen** einmal zu. Bei einer kompletten Straßenangabe lässt du die optionale Spalte frei.

## 3. Alternative für offene Briefe · CSV statt direkter Übergabe

1. Verbinde die Wawi des Versandmandanten und aktiviere die Rückmeldung. Wähle für den Briefversand den Dienstleister **Internetmarke** und den passenden Tarif.
2. Erstelle in JTL-Wawi unter **Versand → Import- / Exportvorlagen → Versanddaten-Import** eine eigene Vorlage. Lege für diese Wawi einen eigenen Eingangsordner an. Verwende dafür keinen Ordner, aus dem Versandstudio Aufträge einliest.
3. Öffne **Einstellungen → JTL-Wawi → JTL-Versandarten → Internetmarke · Erweitert → Erweiterte Einstellungen → CSV-Versanddatenimport einrichten**. Aktiviere **CSV für offene JTL-Lieferscheine bereitstellen** und wähle den Eingangsordner aus. Stelle die Spaltenfolge und die Kopfzeile passend zur JTL-Vorlage ein. Bestätige die Zuordnung und speichere.
4. Wähle im Reiter **Versand** die Arbeitsweise **Offene Lieferscheine**. Lege in JTL einen offenen Lieferschein mit genau einem Paket an. Prüfe Adresse, Tarif und Betrag vor dem Kauf. Für eine bereits bezahlte Einzelmarke wählst du im **Archiv** per Rechtsklick **Einem JTL-Lieferschein zuordnen …**. Verwende nur eine freie Marke, deren Ausdruck für genau diese Sendung bestimmt ist.
5. Prüfe den ersten Import mit **Versand → Lieferscheine → Offen → Versanddaten importieren → Vorschau** in JTL. Wähle die Vorlage und die erzeugte Datei. Importiere nur bei korrekter Zuordnung. Wenn der Arbeitsplatz bereits automatisch importiert, kontrolliere stattdessen das Importprotokoll. Starte keine zweite Einlesung.

### Optional automatisch in JTL-Packtisch+ einlesen

Der automatische Import betrifft nur die Rückmeldung an JTL. Bei der Auswahl **Offene Lieferscheine** bestätigst du den Kauf weiterhin selbst. Verwenden zwei PCs denselben Importordner, müssen beide darauf zugreifen können. Lege nur eine Stelle fest, die die Datei einliest.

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

## 4. Druck und Rückmeldung prüfen

- Ein Druckfehler ändert den bezahlten Kauf nicht. Prüfe Kauf, Druck und JTL-Rückmeldung getrennt. Wenn Porto bereits bezahlt ist, kaufe keine zweite Marke.
- Bei **JTL-Import ausstehend** öffne im Archiv per Rechtsklick **JTL-Import prüfen …**. Prüfe Ordner, Vorlage, Paket und JTL-Importprotokoll. **Erneut abgleichen** liest nur den Status. Eine bereits übergebene oder möglicherweise eingelesene Datei wird nicht erneut erzeugt. Wenn die Vorbereitung vor der Übergabe fehlgeschlagen ist, kannst du nach Behebung **CSV bereitstellen** wählen.
- **Bestätigt** bedeutet, dass Versandstudio den Versandstatus und die Referenz in JTL wiedergefunden hat. Ob eBay, Amazon oder ein Shop die Daten übernommen haben, prüfst du in JTL und auf der jeweiligen Plattform.

## Sonderfall für ältere Abläufe · Manuelle Wawi-Datei aus dem Archiv

Diese separate Vorlage mit **vier Spalten** dient der manuellen Rückmeldung bereits gekaufter Internetmarken über die Lieferscheinnummer. Verwende sie ausschließlich für passende Wawi-Lieferscheine außerhalb des oben beschriebenen Paketimports. Ein Kauf darf nur einmal zurückgemeldet werden.

1. Klicke im **Archiv** mit der rechten Maustaste auf einen passenden Kauf und wähle **Wawi-Datei erstellen**. Gib das tatsächliche Versanddatum ein. Die Rückdatei liegt im Unterordner „wawi-rueckimport“. Du kannst auch eine Wawi-Sammeldatei für mehrere Käufe erstellen.
2. Erstelle eine eigene Importvorlage in JTL-Wawi. Wähle UTF-8 mit BOM und Semikolon als Trennzeichen. Überspringe die Kopfzeile. Ordne die Spalten der Reihe nach **ID-Nummer** (hier die Lieferscheinnummer), **Tracking-Nr.**, **Versanddatum** (TT.MM.JJJJ) und **Versandinfos** zu. Ohne Tracking-ID bleibt das zweite Feld leer. Die Markennummer steht in den Versandinfos.
3. Prüfe in der JTL-Vorschau Mandant, Lieferschein und Datum. Importiere nur bei korrekter Zuordnung. Der Export allein bestätigt keinen Import. Prüfe vor einem weiteren Versuch das JTL-Importprotokoll.

## JTL-Anleitungen

- [Versanddatenaustausch in JTL-Packtisch+](https://guide.jtl-software.com/jtl-wawi/jtl-packtisch/versandverwaltung/)
- [Importvorlage einrichten](https://guide.jtl-software.com/jtl-wawi/versand/vorlagen-fuer-versanddatenimport-bearbeiten/)
- [Import mit Vorschau durchführen](https://guide.jtl-software.com/jtl-wawi/versand/versanddatenimport-durchfuehren/)
- [Paketnummer und automatischer Import in JTL-WMS](https://guide.jtl-software.com/jtl-wms/warenausgang/versanddatenexport-in-jtl-wms/)
