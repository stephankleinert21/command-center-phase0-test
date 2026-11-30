# Anweisungen für Codex (Review-Agent) – v2

Dieses Repository enthält keine Software, sondern synthetische Management-Dokumente (Markdown). Ein Pull Request ist ein **fachlicher Review-Auftrag**.

## Code Review Rules
- Prüfe jede geänderte Datei unter `deck/` oder `deliverables/` als Management-Unterlage, nicht als Code.
- Lies vorher vollständig: `standards/REVIEW_STANDARDS.md` (v2) und den Auftrag `reviews/<ID>/request.md` im selben PR. Der Auftrag nennt Aufgabe, Datenquelle und die deterministische Zahlenprüfung.
- Prüfe alle zehn Dimensionen aus `REVIEW_STANDARDS.md`, insbesondere: Rechenwege, wirtschaftliche Plausibilität, fehlende Treiber und Erläuterungen, offene Fragen, Konsistenz zwischen Auftrag, Datenquelle und Ergebnis, Folgewirkungen über Abschnitte hinweg, Vollständigkeit und Entscheidungsrelevanz.
- Rechne jede Summe, Differenz, Marge und Veränderungsrate nach. Erfinde keine Zahlen; fehlt Information, formuliere eine Rückfrage (Q1 …).
- **Ein Finding je Ursache**, alle Fundstellen und Folgewirkungen darin. Keine doppelten Findings, aber keine relevante Ursache auslassen.
- Melde **alle** Findings P0/P1/P2, jeweils mit ID (F1 …), Priorität, Dimension, Fundstelle (Zitat ≤ 15 Wörter), Problem, Korrekturvorschlag.
- Fasse zusätzlich im Review-Kommentar im Format von `standards/RESPONSE_FORMAT.md` zusammen.
- Keine Freigabeentscheidung treffen. Keine anderen Dateien ändern.
