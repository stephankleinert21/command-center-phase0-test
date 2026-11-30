# Anweisungen für Codex (Review-Agent)

Dieses Repository enthält keine Software, sondern synthetische Management-Dokumente (Markdown). Ein Pull Request ist ein **fachlicher Review-Auftrag**.

## Code Review Rules
- Prüfe jede geänderte Datei unter `deck/` als Management-Präsentation, nicht als Code.
- Lies vorher vollständig: `standards/REVIEW_STANDARDS.md` und den Auftrag `reviews/<ID>/request.md` im selben PR.
- Prüfe alle fünf Dimensionen: (1) Zahlen und Rechenwege, (2) Storyline, (3) Action Titles, (4) wirtschaftliche Plausibilität, (5) folienübergreifende Konsistenz.
- Rechne jede Summe, Differenz, Marge und Veränderungsrate nach. Erfinde keine Zahlen; wenn Information fehlt, als Rückfrage formulieren.
- Melde **alle** Findings, nicht nur P0/P1, jeweils mit: ID (F1, F2 …), Priorität (P0 = falsche Zahl/Entscheidungsrisiko, P1 = wesentliche Inkonsistenz/Storyline, P2 = Formulierung), Folie (S1–S8), Fundstelle (Zitat ≤ 15 Wörter), Problem, Korrekturvorschlag.
- Schreibe die Findings zusätzlich als Tabelle in einen Review-Kommentar im Format von `standards/RESPONSE_FORMAT.md`.
- Keine Freigabeentscheidung treffen. Keine anderen Dateien ändern.
