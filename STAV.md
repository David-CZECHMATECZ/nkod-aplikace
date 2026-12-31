# Stav zdroje

Měřeno: 2026-12-31 06:01

| # | Test | Kód | Čas | Poznámka |
|---|------|-----|-----|----------|
| 1 | `/` | 200 | 0.3 s | - |
| 2 | `/aplikace` | bez odpovědi | 2415.9 s | TimeoutError |
| 3 | `/sparql` | bez odpovědi | 27.0 s | TimeoutError |

| # | Co | Hodnota |
|---|----|---------|
| 1 | Stav datových cest | mimo provoz |
| 2 | Poslední snímek | 2026-12-14 |
| 3 | Dní bez nových dat | 17 |

Zelená homepage není zelená data: `/` je statická stránka, kterou
servíruje Azure Front Door i tehdy, když origin s daty neodpovídá.
Proto se měří všechny tři cesty zvlášť.
