# NKOD aplikace — monitor nových aplikací nad českými otevřenými daty

Denní série evidence aplikací registrovaných v **Národním katalogu otevřených
dat** (NKOD, [data.gov.cz/aplikace](https://data.gov.cz/aplikace)). Repozitář
neodpovídá na otázku „jaké aplikace existují“ — na to stačí portál. Odpovídá
na otázku, kterou portál neumí: **co je nového a od kdy**.

- **Autor:** David Havlík
- **Sledovaný zdroj:** `https://data.gov.cz/aplikace`
- **Série:** 4. 10. 2026 → 14. 12. 2026 (65 denních snímků)
- **Aktuální stav zdroje:** viz [`STAV.md`](STAV.md) — od 15. 12. 2026 datové
  cesty portálu neodpovídají

## Co tu je

| # | Cesta | Co to je |
|---|-------|----------|
| 1 | `data/apps.csv` | poslední snímek evidence, 80 aplikací, středník jako oddělovač |
| 2 | `data/snapshots/snapshot_YYYY-MM-DD.json` | denní snímky tak, jak je crawler uložil |
| 3 | `data/changes/changes_YYYY-MM-DD.json` | denní diff proti předchozímu snímku (`added`, `removed`, `changed`) |
| 4 | `data/prirustky.csv` | všechny přírůstky série na jednom místě, strojově |
| 5 | `CHANGES.md` | táž historie ke čtení: přírůstky, úbytky, mezery v sérii |
| 6 | `STAV.md` | měření zdroje k datu poslední aktualizace |
| 7 | `scripts/` | generátor historie, měření stavu a obnovovací skript |

## Co tu záměrně není

| # | Co | Proč |
|---|----|------|
| 1 | popisy, karty a překlady cs/en/es | katalogová část života aplikací patří do [osintczech](https://github.com/David-CZECHMATECZ/osintczech); dva zdroje pravdy by se rozešly |
| 2 | denní souhrny crawleru (`report_*`) | duplikují snímky, čtenáře zajímá rozdíl, ne pět formátů téhož |
| 3 | seznamy datových sad | jiná vrstva katalogu, jiný tok; sady mají vlastní hlídač |
| 4 | provozní logy a stav cronu | patří k pipeline, ne k datům |

## Metodika a meze

| # | Pravidlo | Co z toho plyne |
|---|----------|-----------------|
| 1 | Evidence není živá adresa | aplikace může být v NKOD vedená jako „Funkční“ a mít mrtvý host (naměřeno 12. 12. 2026 u MCP serveru českých otevřených dat) |
| 2 | Tok je malý | 17 přírůstků za 2,5 měsíce, tedy ~0,7 nové aplikace týdně; ticho v `CHANGES.md` je normální stav, ne porucha |
| 3 | `app_id` není spojité | číslování má děry a část aplikací má písmené ID (R1–R8); počet se nikdy neodvozuje z nejvyššího čísla |
| 4 | Snímek je denní, ne realtime | aplikace zapsaná odpoledne se v sérii objeví až druhý den |
| 5 | Název je název z evidence | titulek se nepřepisuje do redakční podoby, aby šel dohledat v NKOD |
| 6 | Popis v NKOD je dlouhý | medián 321 znaků; do katalogu se nepřebírá, přepisuje se |

## Aktualizace

`scripts/update.sh` zkopíruje nové snímky z běžící pipeline, přegeneruje
`CHANGES.md` a `STAV.md`, a commit + push udělá, když se některý sledovaný
soubor změnil. Každý běh zapíše nové razítko měření — commit je tedy i
heartbeat, že monitor žije. Do chatu ale promluví jen tehdy, když přibyl
snímek nebo se změnil stav zdroje; jinak mlčí.

```
/usr/bin/python3 scripts/build_changes.py
/usr/bin/python3 scripts/stav_zdroje.py
```

### Co běží a co ne (stav 31. 12. 2026)

Crawler, který plnil snímky, ani klon, ze kterého `update.sh` kopíruje
(`/home/ubuntu/projects/04_crawls/10_data.gov.cz`), na současném stroji
neexistují — série snímků proto končí 14. 12. 2026 a sama se neobnoví.
Denně ale běží **měření stavu zdroje** (`scripts/stav_zdroje.py`) přes cron
Lucy: přepíše `STAV.md` a commitne, takže razítko v `STAV.md` je i nadále
heartbeat. Snímky se doplní, až bude crawler znovu spuštěný a zdroj
`/aplikace` bude odpovídat.

## Licence

| # | Co | Licence |
|---|----|---------|
| 1 | data a texty (`data/`, `CHANGES.md`, `STAV.md`) | CC BY 4.0 — viz [`LICENSE`](LICENSE); zdroj dat: Digitální a informační agentura, portál data.gov.cz |
| 2 | kód (`scripts/`) | MIT — viz [`LICENSE-CODE`](LICENSE-CODE) |

Data pocházejí z evidence veřejné správy; u každého záznamu je původní odkaz
do NKOD i na web aplikace. Chyby v evidenci jsou chybami zdroje, ne tohoto
repozitáře — opravy patří do NKOD.

Obsah byl vytvořen za přispění AI. Umělá inteligence může dělat chyby, proto
si výstupy pečlivě zkontrolujte.
