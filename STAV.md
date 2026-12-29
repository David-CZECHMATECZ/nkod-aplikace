# Stav zdroje

Měřeno: 2026-12-29 12:52

| # | Test | Kód | Čas | Poznámka |
|---|------|-----|-----|----------|
| 1 | `/` | 200 | 0.4 s | - |
| 2 | `/aplikace` | 504 | 30.6 s | OriginTimeout (Azure Front Door) |
| 3 | `/sparql` | bez odpovědi | 27.3 s | TimeoutError |

| # | Co | Hodnota |
|---|----|---------|
| 1 | Stav datových cest | mimo provoz |
| 2 | Poslední snímek | 2026-12-14 |
| 3 | Dní bez nových dat | 15 |

Zelená homepage není zelená data: `/` je statická stránka, kterou
servíruje Azure Front Door i tehdy, když origin s daty neodpovídá.
Proto se měří všechny tři cesty zvlášť.
