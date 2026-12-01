**Kurzvorlage Budget 2027 – Alpha GmbH (Entwurf, nicht freigabereif)**

**Umsatzbrücke 2026 → 2027 (Mio. EUR)**

| Position | Wert |
|---|---|
| Umsatz 2026 | 200,0 |
| Preis | +6,0 |
| Volumen | +4,0 |
| Mix | −2,0 |
| **Summe laut Rechnung** | **208,0** |
| Umsatz 2027 laut Auftrag | 210,0 |
| **Differenz** | **2,0 (unerklärt)** |

**EBITDA und Marge**
- EBITDA 2027: 35,0 (2026: 25,0)
- Marge auf Umsatz 210,0: **16,7 %**
- Marge auf Umsatz 208,0: **16,8 %**
- Die angegebenen **17,5 %** ergeben sich nur aus 35,0 / 200,0, also auf Basis des Umsatzes 2026. Das ist rechnerisch falsch.

**Kernaussage (angepasst)**
Die Marge steigt von 12,5 % auf rund 16,7–16,8 %, also um etwa +4,2 Prozentpunkte. Der Anstieg ist deutlich, aber geringer als angegeben.

**QA-Befunde vor dem Lenkungskreis (Freitag)**
1. Die Umsatzbrücke schließt nicht. Entweder fehlt ein Effekt von +2,0, oder der Zielumsatz ist 208,0.
2. Die Marge von 17,5 % ist falsch berechnet und muss korrigiert werden.
3. Plausibilität: Das EBITDA steigt um +10,0 (+40 %), der Umsatz nur um +4–5 %. Eine EBITDA-Brücke (Kosten, Effizienz) fehlt und sollte ergänzt werden.
4. Hinweis zur Python-Prüfung: Das Ergebnis meldet zu Recht Fehler. Die ausgegebenen Werte (8,0 / 202,0 / 100 %) sind aber selbst fehlerhaft geparst. Die Werte oben sind manuell nachgerechnet.

**Nächster Schritt:** Die korrekte Umsatzbrücke und die EBITDA-Brücke beim CFO M. Muster klären. Danach Marge und Kernaussage final setzen.