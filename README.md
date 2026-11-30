# command-center-phase0-test (synthetisch)
Isoliertes Testrepository für Phase 0 des Personal AI Command Center. **Nur synthetische Daten.** Keine Mandanteninformationen.
Zweck: Cross-AI Review eines Management-Dokuments (Budgetpräsentation) durch Codex auf GitHub, Übernahme der Findings durch Claude.

Ablauf: Claude legt je Review einen Branch `review/<ID>` mit `deck/` und `reviews/<ID>/request.md` an und öffnet einen Pull Request. Codex prüft den PR automatisch nach `AGENTS.md` und `standards/`. Claude übernimmt die Findings in `reviews/<ID>/disposition.csv`.
