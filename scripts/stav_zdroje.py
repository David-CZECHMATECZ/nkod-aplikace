#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""stav_zdroje.py — změří, jestli NKOD na datových cestách odpovídá, a napíše STAV.md.

Tři testy, protože homepage a data jsou dvě různé věci:
  1) /                     statická stránka portálu
  2) /aplikace             evidence aplikací (to, co tento repo sleduje)
  3) /sparql               SPARQL endpoint (datová vrstva)
Výsledek je jeden z: 200 (odpovídá), 504 OriginTimeout (brána čekala na
origin), bez odpovědi (timeout), jiný kód.
"""
import datetime
import json
import os
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TESTS = [("/", 15), ("/aplikace", 35), ("/sparql", 25)]
UA = "nkod-aplikace-monitor/1.0 (+https://github.com/David-CZECHMATECZ/nkod-aplikace)"


def test(cesta, limit):
    url = "https://data.gov.cz" + cesta
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    t0 = datetime.datetime.now()
    try:
        with urllib.request.urlopen(req, timeout=limit) as r:
            body = r.read(4000).decode("utf-8", "ignore")
            kod = r.status
        poznamka = ""
        if "OriginTimeout" in body:
            poznamka = "OriginTimeout (Azure Front Door)"
        return kod, (datetime.datetime.now() - t0).total_seconds(), poznamka
    except urllib.error.HTTPError as e:
        telo = e.read(4000).decode("utf-8", "ignore")
        poznamka = "OriginTimeout (Azure Front Door)" if "OriginTimeout" in telo else ""
        return e.code, (datetime.datetime.now() - t0).total_seconds(), poznamka
    except Exception as e:  # noqa: BLE001
        return 0, (datetime.datetime.now() - t0).total_seconds(), type(e).__name__


def posledni_snimek():
    d = os.path.join(ROOT, "data", "snapshots")
    if not os.path.isdir(d):
        return None
    snimky = sorted(f for f in os.listdir(d) if f.startswith("snapshot_"))
    return snimky[-1][len("snapshot_"):-len(".json")] if snimky else None


def main():
    mereni = []
    for cesta, limit in TESTS:
        kod, cas, poz = test(cesta, limit)
        mereni.append((cesta, kod, cas, poz))
    posledni = posledni_snimek()
    dnes = datetime.date.today()
    dni = None
    if posledni:
        dni = (dnes - datetime.date(*[int(x) for x in posledni.split("-")])).days

    stav = "v provozu" if all(m[1] == 200 for m in mereni) else "mimo provoz"
    radky = [
        "# Stav zdroje",
        "",
        "Měřeno: %s" % datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "",
        "| # | Test | Kód | Čas | Poznámka |",
        "|---|------|-----|-----|----------|",
    ]
    for i, (cesta, kod, cas, poz) in enumerate(mereni, 1):
        radky.append("| %d | `%s` | %s | %.1f s | %s |"
                     % (i, cesta, kod or "bez odpovědi", cas, poz or "-"))
    radky += [
        "",
        "| # | Co | Hodnota |",
        "|---|----|---------|",
        "| 1 | Stav datových cest | %s |" % stav,
        "| 2 | Poslední snímek | %s |" % (posledni or "-"),
        "| 3 | Dní bez nových dat | %s |" % (dni if dni is not None else "-"),
        "",
        "Zelená homepage není zelená data: `/` je statická stránka, kterou",
        "servíruje Azure Front Door i tehdy, když origin s daty neodpovídá.",
        "Proto se měří všechny tři cesty zvlášť.",
        "",
    ]
    cesta = os.path.join(ROOT, "STAV.md")
    with open(cesta, "w", encoding="utf-8") as fh:
        fh.write("\n".join(radky))
    print("STAV.md: %s (posledni snimek %s, %s dni)" % (stav, posledni, dni))
    return 0


if __name__ == "__main__":
    sys.exit(main())
