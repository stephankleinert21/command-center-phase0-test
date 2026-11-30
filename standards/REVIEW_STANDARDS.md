# Review-Standards v2 (synthetische Testfassung, Phase 1A)
In der Produktion werden hier die freigegebenen Standards aus dem bestehenden Toolkit referenziert, nicht kopiert.
v2 ergänzt die Dimensionen 6–10 aus dem Vergleich Codex vs. ChatGPT (Phase 0) und legt Regeln gegen doppelte Findings fest.

## Prüfdimensionen
1. **Zahlen und Rechenwege**: Jede Summe, Brücke, Differenz, Marge und Veränderungsrate nachrechnen (Toleranz 0,1). Gleiche Kennzahl = gleicher Wert überall.
2. **Storyline**: Die Zusammenfassung verdichtet die Kernaussagen korrekt; keine Aussage ohne Beleg.
3. **Action Titles**: Jede Folie/jeder Abschnitt hat eine vollständige Kernaussage (So-what), die vom Inhalt gedeckt ist. Reine Themenlabels sind ein Finding.
4. **Wirtschaftliche Plausibilität**: Passen Treiber und Entwicklung zusammen (Preis/Volumen/Mix, Personalkosten vs. FTE und Tarif, Cashflow vs. EBITDA, Capex, Working Capital, Steuern, Einmaleffekte)? Ist die Größenordnung branchenüblich?
5. **Konsistenz**: Begriffe, Perioden, Einheiten, Vorzeichen und Werte identisch.
6. **Fehlende Erläuterungen und Treiber**: Wesentliche Veränderungen (> 5 % oder > 1 Mio.) ohne genannten Treiber oder ohne Überleitung sind ein Finding.
7. **Offene Fragen**: Was muss der Ersteller klären, bevor die Unterlage entscheidungsfähig ist? Als Frage formulieren, nicht raten.
8. **Auftrag – Datenquelle – Ergebnis**: Beantwortet das Ergebnis den Auftrag aus `reviews/<ID>/request.md`? Stammen die Zahlen aus der genannten Quelle bzw. dem Auftrag? Abweichungen zwischen Auftragszahlen und verwendeten Zahlen sind P0.
9. **Folienübergreifende Zusammenhänge**: Folgewirkungen prüfen (z. B. Umsatzänderung → EBITDA → Marge → Cashflow → Summary).
10. **Vollständigkeit und Entscheidungsrelevanz**: Fehlt etwas, das der Entscheider braucht (Risiken, Alternativen, Annahmen, Sensitivität, nächster Schritt)? Ist klar, welche Entscheidung verlangt wird?

## Priorität
- **P0**: falsche Zahl, Widerspruch zu Auftrag/Quelle oder Entscheidungsrisiko.
- **P1**: wesentliche Inkonsistenz, Storyline-/Plausibilitätsproblem, fehlender Treiber, Lücke mit Entscheidungsrelevanz.
- **P2**: Formulierung, Format, Action Title.

## Regeln gegen doppelte Findings (ohne relevante zu verlieren)
- **Ein Finding je Ursache.** Wirkt ein Fehler an mehreren Stellen, ein Finding mit allen Fundstellen und dem Abschnitt „Folgewirkungen“.
- Ein eigenes Finding für eine Folgestelle nur, wenn sie eine **eigene** Korrektur braucht (z. B. eine zusätzlich falsch gerechnete Marge).
- Erst alle Findings sammeln, dann zusammenführen, dann nach Priorität sortieren.
- Keine Findings zu Punkten, die durch ein anderes Finding vollständig erledigt werden.
- Offene Fragen getrennt als Q1, Q2 … sammeln; eine Frage, die schon als Finding formuliert ist, nicht wiederholen.
