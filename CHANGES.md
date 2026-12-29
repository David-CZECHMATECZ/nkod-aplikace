# Změny evidence NKOD aplikací

Denní série snímků [Národního katalogu otevřených dat](https://data.gov.cz/aplikace). Repozitář hlídá, co je nového: která aplikace přibyla, která ubyla a která změnila stav. Katalogová část (popisy, karty, překlady) tu záměrně není, ta patří do [osintczech](https://github.com/David-CZECHMATECZ/osintczech).

| # | Co | Hodnota |
|---|----|---------|
| 1 | Série | 2026-10-04 až 2026-12-14 |
| 2 | Snímků | 65 |
| 3 | Aplikací v posledním snímku | 80 |
| 4 | Přírůstků v sérii | 17 |
| 5 | Úbytků v sérii | 0 |

## Přírůstky

| # | Datum | Aplikace | Téma | Platforma | Odkaz |
|---|-------|----------|------|-----------|-------|
| 1 | 2026-11-02 | GetStat – analýza veřejných zakázek ve stavebnictví | Hospodářství a finance | Web | [getstat.app/countries/czech-republic](https://getstat.app/countries/czech-republic) |
| 2 | 2026-11-10 | El Vínculo | Hospodářství a finance | Web | [el-vinculo.com/cs](https://el-vinculo.com/cs) |
| 3 | 2026-11-10 | Než to podepíšeš | Hospodářství a finance | Web | [neztopodepises.cz](https://neztopodepises.cz/) |
| 4 | 2026-11-12 | SoudyApp.cz | Spravedlnost, právní systém a veřejná bezpečnost | Web | [aplikace.soudyapp.cz](https://aplikace.soudyapp.cz) |
| 5 | 2026-11-13 | Městomat | Vzdělávání, kultura a sport | Web | [mestomat.cz](https://mestomat.cz) |
| 6 | 2026-11-13 | Pracigo – Pracovní nabídky v Česku s oficiální mzdovou referencí (ČSÚ) | Hospodářství a finance | Web | [pracigo.com](https://pracigo.com) |
| 7 | 2026-11-13 | Prohlížeč otevřených dat | Vláda a veřejný sektor | Web | [nastroje.egdilna.cz/opendata](https://nastroje.egdilna.cz/opendata) |
| 8 | 2026-11-20 | RareCar – jak vzácné je vaše auto? | Doprava | Web | [rarecar.eu/cz](https://rarecar.eu/cz/) |
| 9 | 2026-11-24 | DomovProRodice.cz – domovy pro seniory v celé ČR | Zdraví | Web | [domovprorodice.cz](https://domovprorodice.cz) |
| 10 | 2026-11-24 | Hlídač POR | Zemědělství, rybolov, lesnictví a výživa | Web | [hlidacpor.zoradata.app](https://hlidacpor.zoradata.app) |
| 11 | 2026-12-01 | ChristmasWanders – vlaky mezi vánočními trhy | Doprava | Web | [christmaswanders.com/map/?base=prague-christmas-](https://christmaswanders.com/map/?base=prague-christmas-market) |
| 12 | 2026-12-04 | Road.me – kalkulačka nákladů cesty a plánovač tras po Evropě | Doprava | iOS | [road.me/calculator](https://road.me/calculator/) |
| 13 | 2026-12-12 | Agro GPS – digitální evidence prací na poli | Zemědělství, rybolov, lesnictví a výživa | iOS | [agrogps.eu/cs](https://agrogps.eu/cs/) |
| 14 | 2026-12-12 | Česká otevřená data pro AI asistenty (MCP server) | Vláda a veřejný sektor | Web | [czech-open-data.hathoriel.workers.dev/mcp](https://czech-open-data.hathoriel.workers.dev/mcp) |
| 15 | 2026-12-12 | GetStat – analýza veřejných zakázek v Česku | Hospodářství a finance | Web | [getstat.app/countries/czech-republic](https://getstat.app/countries/czech-republic) |
| 16 | 2026-12-12 | Helpvio – vyhledávač sociálních služeb | Zdraví | Web | [www.helpvio.cz](https://www.helpvio.cz) |
| 17 | 2026-12-12 | Parcel GPS – katastrální parcely na mapě | Regiony a města | iOS | [www.parcelgps.com/cs](https://www.parcelgps.com/cs) |

## Úbytky

V sérii zatím žádný úbytek.

## Změny u existujících aplikací

| # | Datum | Změněných záznamů |
|---|-------|-------------------|
| 1 | 2026-11-13 | 62 |
| 2 | 2026-11-27 | 1 |

Crawler u změny ukládá celý záznam, ne rozdíl pole proti poli. Co přesně se změnilo, se dá zjistit porovnáním dvou snímků v `data/snapshots/`; hromadná změna (62 záznamů 13. 11. 2026) bývá spíš nové uložení záznamů než 62 věcných změn.

## Mezery v sérii

Snímek vzniká, když crawler doběhne. Chybějící den není ticho zdroje, ale chybějící měření:

Chybí: 2026-10-12, 2026-10-24, 2026-10-25, 2026-10-31, 2026-11-05, 2026-11-16, 2026-12-05

## Výpadek zdroje

Od 15. 12. 2026 portál na datových cestách neodpovídá: `/aplikace` a `/sparql` vrací 504 OriginTimeout z Azure Front Door, statická homepage jede. Poslední snímek je proto z 14. 12. 2026. Aktuální měření drží [`STAV.md`](STAV.md).
