# Stav zdroje

Měřeno: 2026-12-31 04:19

| # | Test | Kód | Čas | Poznámka |
|---|------|-----|-----|----------|
| 1 | `/` | 200 | 0.3 s | - |
| 2 | `/aplikace` | 504 | 30.4 s | OriginTimeout (Azure Front Door) |
| 3 | `/sparql` | bez odpovědi | 26.8 s | TimeoutError |

| # | Co | Hodnota |
|---|----|---------|
| 1 | Stav datových cest | mimo provoz |
| 2 | Poslední snímek | 2026-12-14 |
| 3 | Dní bez nových dat | 17 |

Zelená homepage není zelená data: `/` je statická stránka, kterou
servíruje Azure Front Door i tehdy, když origin s daty neodpovídá.
Proto se měří všechny tři cesty zvlášť.
