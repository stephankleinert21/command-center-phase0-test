#!/usr/bin/env python3
"""Deterministischer Vorab-Check (Claude-Seite): Summen in Markdown-Tabellen nachrechnen."""
import re,sys
def num(s):
    s=s.replace("**","").replace("−","-").replace("+","").replace("%","").strip()
    try: return float(s.replace(".","").replace(",","."))
    except: return None
lines=open(sys.argv[1],encoding="utf-8").read().splitlines(); slide=None; rows=[]
def check():
    if len(rows)<3: return
    head,body=rows[0],rows[1:]
    tot=[r for r in body if "Summe" in r[0] or "**" in r[0]]
    if not tot: return
    t=tot[-1]; parts=[r for r in body if r is not t and not r[0].startswith("Marge")]
    for c in range(1,len(t)):
        vals=[num(r[c]) for r in parts if c<len(r)]; tv=num(t[c]) if c<len(t) else None
        if tv is None or None in vals or "%" in t[c]: continue
        s=round(vals[0]-sum(vals[1:]),1) if parts[0][0].startswith("Umsatz") and "EBITDA" in t[0] else round(sum(vals),1)
        if abs(s-tv)>0.1: print(f"{slide}: Spalte '{head[c].strip()}' Summe {tv} ≠ Rechnung {s}")
for l in lines+[""]:
    if l.startswith("## "): check(); rows=[]; slide=l[3:].split("–")[0].strip()
    elif l.startswith("|") and not set(l)<=set("|-: "): rows.append([x.strip() for x in l.strip("|").split("|")])
    elif not l.startswith("|"): check(); rows=[]
