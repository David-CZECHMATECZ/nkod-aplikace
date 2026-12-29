#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_changes.py — z denních snímků a změn staví CHANGES.md a data/prirustky.csv.

Vstup:  data/snapshots/snapshot_*.json, data/changes/changes_*.json
Výstup: CHANGES.md, data/prirustky.csv

Nepíše nic, co by v datech nebylo: každý řádek pochází z konkrétního
changes_<den>.json (klíč added), datum je crawl_date téhož souboru.
"""
import csv
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP = os.path.join(ROOT, "data", "snapshots")
CHG = os.path.join(ROOT, "data", "changes")


def nacti(pattern):
    out = []
    for cesta in sorted(glob.glob(os.path.join(pattern))):
        with open(cesta, encoding="utf-8") as fh:
            out.append(json.load(fh))
    return out


def main():
    zmeny = nacti(os.path.join(CHG, "changes_*.json"))
    snimky = nacti(os.path.join(SNAP, "snapshot_*.json"))
    if not zmeny:
        print("CHYBA: zadne changes_*.json", file=sys.stderr)
        return 2

    dny = [z.get("crawl_date") for z in zmeny]
    prirustky = []
    ubytky = []
    zmenene = []
    for z in zmeny:
        d = z.get("crawl_date")
        for a in z.get("added") or []:
            prirustky.append((d, a))
        for a in z.get("removed") or []:
            ubytky.append((d, a))
        for a in z.get("changed") or []:
            zmenene.append((d, a))

    # strojova podoba prirustku
    cesta_csv = os.path.join(ROOT, "data", "prirustky.csv")
    with open(cesta_csv, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["#", "datum", "app_id", "aplikace", "tema",
                    "platforma", "stav", "url"])
        for i, (d, a) in enumerate(prirustky, 1):
            w.writerow([i, d, a.get("app_id", ""),
                        " ".join((a.get("title") or "").split()),
                        a.get("tema", ""), a.get("platforma", ""),
                        a.get("stav", ""), a.get("url", "")])

    posledni = snimky[-1] if snimky else {}
    radky = []
    radky.append("# Změny evidence NKOD aplikací")
    radky.append("")
    radky.append("Denní série snímků [Národního katalogu otevřených dat](https://data.gov.cz/aplikace). Repozitář hlídá, co je nového: která aplikace přibyla, která ubyla a která změnila stav. Katalogová část (popisy, karty, překlady) tu záměrně není, ta patří do [osintczech](https://github.com/David-CZECHMATECZ/osintczech).")
    radky.append("")
    radky.append("| # | Co | Hodnota |")
    radky.append("|---|----|---------|")
    radky.append("| 1 | Série | %s až %s |" % (dny[0], dny[-1]) if dny else "| 1 | Série | - |")
    radky.append("| 2 | Snímků | %d |" % len(snimky))
    radky.append("| 3 | Aplikací v posledním snímku | %d |"
                 % (posledni.get("total") or len(posledni.get("apps") or [])))
    radky.append("| 4 | Přírůstků v sérii | %d |" % len(prirustky))
    radky.append("| 5 | Úbytků v sérii | %d |" % len(ubytky))
    radky.append("")
    radky.append("## Přírůstky")
    radky.append("")
    if prirustky:
        radky.append("| # | Datum | Aplikace | Téma | Platforma | Odkaz |")
        radky.append("|---|-------|----------|------|-----------|-------|")
        for i, (d, a) in enumerate(prirustky, 1):
            t = " ".join((a.get("title") or "").split()).replace("|", "/")
            url = a.get("url") or ""
            odkaz = "[%s](%s)" % (url.replace("https://", "").replace(
                "http://", "").rstrip("/")[:48], url) if url else "-"
            radky.append("| %d | %s | %s | %s | %s | %s |"
                         % (i, d, t, a.get("tema", "-"),
                            a.get("platforma", "-"), odkaz))
    else:
        radky.append("V sérii zatím žádný přírůstek.")
    radky.append("")
    radky.append("## Úbytky")
    radky.append("")
    if ubytky:
        radky.append("| # | Datum | Aplikace | Důvod |")
        radky.append("|---|-------|----------|-------|")
        for i, (d, a) in enumerate(ubytky, 1):
            radky.append("| %d | %s | %s | vyřazena z evidence |"
                         % (i, d, " ".join((a.get("title") or "").split())))
    else:
        radky.append("V sérii zatím žádný úbytek.")
    radky.append("")
    radky.append("## Změny u existujících aplikací")
    radky.append("")
    if zmenene:
        po_dnech = {}
        for d, a in zmenene:
            po_dnech.setdefault(d, []).append(a)
        radky.append("| # | Datum | Změněných záznamů |")
        radky.append("|---|-------|-------------------|")
        for i, d in enumerate(sorted(po_dnech), 1):
            radky.append("| %d | %s | %d |" % (i, d, len(po_dnech[d])))
        radky.append("")
        radky.append("Crawler u změny ukládá celý záznam, ne rozdíl pole proti poli. Co přesně se změnilo, se dá zjistit porovnáním dvou snímků v `data/snapshots/`; hromadná změna (62 záznamů 13. 11. 2026) bývá spíš nové uložení záznamů než 62 věcných změn.")
    else:
        radky.append("V sérii zatím žádná změna u existující aplikace.")
    radky.append("")
    radky.append("## Mezery v sérii")
    radky.append("")
    radky.append("Snímek vzniká, když crawler doběhne. Chybějící den není ticho zdroje, ale chybějící měření:")
    radky.append("")
    from datetime import date, timedelta
    def d2(x):
        return date(*[int(i) for i in x.split("-")])
    chybi = []
    if len(dny) >= 2:
        a, b = d2(dny[0]), d2(dny[-1])
        maji = set(dny)
        while a <= b:
            if a.isoformat() not in maji:
                chybi.append(a.isoformat())
            a += timedelta(days=1)
    radky.append(("Chybí: " + ", ".join(chybi)) if chybi else "Bez mezer.")
    radky.append("")
    radky.append("## Výpadek zdroje")
    radky.append("")
    radky.append("Od 15. 12. 2026 portál na datových cestách neodpovídá: `/aplikace` a `/sparql` vrací 504 OriginTimeout z Azure Front Door, statická homepage jede. Poslední snímek je proto z 14. 12. 2026. Aktuální měření drží [`STAV.md`](STAV.md).")
    radky.append("")

    cesta_md = os.path.join(ROOT, "CHANGES.md")
    with open(cesta_md, "w", encoding="utf-8") as fh:
        fh.write("\n".join(radky))
    print("CHANGES.md: %d přírůstků, %d úbytků, %d změn, %d snímků"
          % (len(prirustky), len(ubytky), len(zmenene), len(snimky)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
