# Stav zdroje

Měřeno: 2027-01-02 05:21

| # | Test | Kód | Čas | Poznámka |
|---|------|-----|-----|----------|
| 1 | `/` | 200 | 0.5 s | - |
| 2 | `/aplikace` | 504 | 31.2 s | OriginTimeout (Azure Front Door) |
| 3 | `/sparql` | bez odpovědi | 25.3 s | TimeoutError |

| # | Co | Hodnota |
|---|----|---------|
| 1 | Stav datových cest | mimo provoz |
| 2 | Poslední snímek | 2026-12-14 |
| 3 | Dní bez nových dat | 19 |

Zelená homepage není zelená data: `/` je statická stránka, kterou
servíruje Azure Front Door i tehdy, když origin s daty neodpovídá.
Proto se měří všechny tři cesty zvlášť.
