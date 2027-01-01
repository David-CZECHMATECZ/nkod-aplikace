# Stav zdroje

Měřeno: 2027-01-01 05:21

| # | Test | Kód | Čas | Poznámka |
|---|------|-----|-----|----------|
| 1 | `/` | 200 | 0.6 s | - |
| 2 | `/aplikace` | 504 | 30.3 s | OriginTimeout (Azure Front Door) |
| 3 | `/sparql` | bez odpovědi | 25.8 s | TimeoutError |

| # | Co | Hodnota |
|---|----|---------|
| 1 | Stav datových cest | mimo provoz |
| 2 | Poslední snímek | 2026-12-14 |
| 3 | Dní bez nových dat | 18 |

Zelená homepage není zelená data: `/` je statická stránka, kterou
servíruje Azure Front Door i tehdy, když origin s daty neodpovídá.
Proto se měří všechny tři cesty zvlášť.
