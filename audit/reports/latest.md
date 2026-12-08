# KnowUS site audit — 2026-12-08 08:08 UTC

**2 high · 25 medium · 33 low** — 856 page visits at 390 px and 360 px phone widths · [this run](https://github.com/knowusadmin/knowus-data/actions/runs/48015479563) (screenshots are in the run's artifacts)

Severity: **high** = a user hits a broken thing (dead tap, error, wrong/stale fact, banned wording, sideways scroll). **medium** = looks wrong or a source link is broken. **low** = worth a look (third-party hiccups, console noise).

## High (2)

### Banned source cited — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `data/candidates/photos.json` | jktforak.com | 1 citation(s) of jktforak.com, which data/sources-policy.json does not allow | — |  |

### Stale data — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/` | officials-meta.json checkedAt 2026-12-02T20:24:44.774Z | The app's "Updated" time is 132 hours old (limit 48) | — |  |

## Medium (25)

### Broken source link — 3

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/KS/local/20027/p14200` | https://cityofcliftonkansas.com/city-business | HTTP 404 | — |  |
| `#/s/MD/local/24031` | https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 | HTTP 404 | — |  |
| `#/s/NY/local/36119/p55530` | https://www.villageofossiningny.gov/environmental-advisory-council | HTTP 404 | — |  |

### Source link server error — 22

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/AL/local/01073/p36448` | https://hueytownal.gov/m/newsflash?cat=1 | HTTP 503 (twice) | — |  |
| `#/s/CA/local/06071/p13210` | http://www.cityofchino.org | HTTP 503 (twice) | — |  |
| `#/s/CT/local/09001/p55990` | https://www.norwalkct.org/ | HTTP 503 (twice) | — |  |
| `#/s/FL/local/12071/p24150` | https://www.fortmyersbeachfl.gov/m/directory | HTTP 503 (twice) | — |  |
| `#/s/GA/local/13129` | http://www.gordoncounty.org | HTTP 503 (twice) | — |  |
| `#/s/IA/local/19021/p75630` | http://www.stormlake.org/ | HTTP 503 (twice) | — |  |
| `#/s/IL/local/17031/p23724` | https://www.elmwoodpark.org/ | HTTP 500 (twice) | — |  |
| `#/s/IL/local/17031/p53000` | https://www.vniles.com/223/Mayor-Board-of-Trustees | HTTP 503 (twice) | — |  |
| `#/s/IN/local/18063/p08416` | http://www.brownsburg.org/ | HTTP 503 (twice) | — |  |
| `#/s/KS/local/20055/p25325` | https://www.garden-city.org/ | HTTP 503 (twice) | — |  |
| `#/s/KS/local/20203` | http://www.WichitaCounty.org | HTTP 503 (twice) | — |  |
| `#/s/MA/local/25009/t00937995` | http://www.manchester.ma.us/ | HTTP 503 (twice) | — |  |
| `#/s/MN/local/27003/p01720` | https://www.anokamn.gov/m/directory | HTTP 503 (twice) | — |  |
| `#/s/MN/local/27015` | http://www.co.brown.mn.us | HTTP 500 (twice) | — |  |
| `#/s/NC/local/37031` | https://www.carteretcountync.gov/ | HTTP 503 (twice) | — |  |
| `#/s/NE/local/31031/p49950` | https://www.valentinene.gov/1209/City-Council | HTTP 503 (twice) | — |  |
| `#/s/PA/local/42003/p46256` | http://www.mckeesport-pa.gov/ | HTTP 503 (twice) | — |  |
| `#/s/TX/local/48363/p48684` | http://www.mineralwellstx.gov/ | HTTP 503 (twice) | — |  |
| `#/s/VA/local/51085/p03368` | https://www.ashlandva.gov/98/Town-Manager | HTTP 503 (twice) | — |  |
| `#/s/VA/local/51161/p81280` | https://www.vintonva.gov/81/Town-Council | HTTP 503 (twice) | — |  |
| `#/s/WA/local/53061/p46685` | http://www.ci.monroe.wa.us/ | HTTP 503 (twice) | — |  |
| `#/s/WA/local/53067/p57220` | https://www.cityofrainierwa.org/m/directory | HTTP 503 (twice) | — |  |

## Low (33)

### Console error — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `(start)` |  | requestStorageAccess: Permission denied. | 360/390 |  |

### Failed network request — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `(start)` | https://content-firebaseappcheck.googleapis.com/v1/projects/knowus-6b767/apps/1:250914929257:web:51f258f30e98de6bff40f8:exchangeRecaptchaEnt | HTTP 403 | 360/390 |  |

### Source link unreachable — 5

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/CT/local/09001/p18430` | http://www.danbury-ct.gov/ | No answer within 20 s (may block automated checks) | — |  |
| `#/s/FL/local/12117/p53575` | https://www.cityofoviedo.net/340/Mayor-Council | No answer within 20 s (may block automated checks) | — |  |
| `#/s/MD/local/24033/p55400` | https://newcarrolltonmd.gov/27/Government | No answer within 20 s (may block automated checks) | — |  |
| `#/s/NY/local/36095/p46866` | https://www.villageofmiddleburgh.com/ | No answer within 20 s (may block automated checks) | — |  |
| `#/s/TX/local/48123/p18092` | https://www.cityofcuero.com/217/Members | No answer within 20 s (may block automated checks) | — |  |

### Website down (app shows "Website currently down") — 26

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/p/p117/positions` | https://www.janjonesforgeorgia.com/ | HTTP 404 | — |  |
| `#/p/p120/positions` | https://www.gasupreme.us/02-27-2025-nels-peterson-to-become-new-chief-justice/ | HTTP 404 | — |  |
| `#/s/AR/local/05007/p05320` | https://www.bentonville.ar.gov/m/newsflash/home/detail/1483 | No answer within 20 s | — |  |
| `#/s/CO/local/08005/p24785` | https://www.englewoodco.gov/government/city-council | HTTP 404 | — |  |
| `#/s/CO/local/08081/p20495` | https://townofdinosaur.colorado.gov/divisions/town-council | HTTP 502 | — |  |
| `#/s/FL/local/12047/p35375` | https://www.jasperfl.gov/ | HTTP 404 | — |  |
| `#/s/FL/local/12086/p49450` | https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials | HTTP 503 | — |  |
| `#/s/ID/local/16087/p12520` | https://www.cambridge.id.gov/mayor-city-council | HTTP 404 | — |  |
| `#/s/KS/local/20103/p38650` | https://www.lansingks.org/m/newsflash/home/detail/100 | HTTP 500 | — |  |
| `#/s/MO/local/29099/p17632` | https://www.crystalcitymo.gov/city-council | HTTP 404 | — |  |
| `#/s/NJ/local/34003/p72420` | https://www.tenaflynj.gov/m/newsflash/home/detail/791 | HTTP 503 | — |  |
| `#/s/NJ/local/34025/p21570` | https://www.englishtownnj.com/team-2 | No answer within 20 s | — |  |
| `#/s/NY/local/36103/p02044` | https://www.amityville.gov/m/newsflash/home/detail/323 | HTTP 503 | — |  |
| `#/s/OH/local/39093/p40544` | http://www.camdentwp.us/about-kipton-village | HTTP 404 | — |  |
| `#/s/OH/local/39107/p69540` | http://www.vil.saint-henry.oh.us | HTTP 404 | — |  |
| `#/s/PA/local/42011/t01165320` | http://www.co.berks.pa.us/Muni/robeson/Pages/ | HTTP 404 | — |  |
| `#/s/PA/local/42017/t01719792` | http://www.doylestownpa.org | No answer within 20 s | — |  |
| `#/s/PA/local/42017/t01749120` | http://www.middletownbucks.org | HTTP 404 | — |  |
| `#/s/SD/local/46135/p73060` | https://www.cityofyankton.org/departments/city-commission/boards-and-committees | HTTP 404 | — |  |
| `#/s/TN/local/47043/p09880` | http://townofburnstn.net/admin.html | HTTP 404 | — |  |
| `#/s/TN/local/47185/p70180` | https://www.spartatn.gov/board-mayor-aldermen | HTTP 404 | — |  |
| `#/s/TX/local/48209/p49600` | https://www.mountaincitytx.gov/contact_0 | HTTP 404 | — |  |
| `#/s/TX/local/48485/p22984` | http://www.electratexas.org/ | HTTP 404 | — |  |
| `#/s/UT/local/49011/p74480` | https://sunsetut.gov/mayor-and-city-council/ | No answer within 20 s | — |  |
| `#/s/WA/local/53033/p45005` | https://www.mercerisland.gov/citycouncil/page/notice-public-hearing-city-council-renewal-interim-regulations-related-related-unit | HTTP 404 | — |  |

…and 1 more (all in `latest.json`).

## Dead source links on the running list (47)

Every link here answered 404/410 or a server error; each run re-checks them and drops the ones that work again. Full list: `audit/reports/dead-links.json`.

- `#/p/p117/positions` → https://www.janjonesforgeorgia.com/ (HTTP 404, since 2026-11-21)
- `#/p/p120/positions` → https://www.gasupreme.us/02-27-2025-nels-peterson-to-become-new-chief-justice/ (HTTP 404, since 2026-12-02)
- `#/s/AL/local/01073/p36448` → https://hueytownal.gov/m/newsflash?cat=1 (HTTP 503, since 2026-12-08)
- `#/s/CA/local/06071/p13210` → http://www.cityofchino.org (HTTP 503, since 2026-12-08)
- `#/s/CO/local/08005/p24785` → https://www.englewoodco.gov/government/city-council (HTTP 404, since 2026-12-02)
- `#/s/CO/local/08081/p20495` → https://townofdinosaur.colorado.gov/divisions/town-council (HTTP 502, since 2026-12-05)
- `#/s/CT/local/09001/p55990` → https://www.norwalkct.org/ (HTTP 503, since 2026-12-08)
- `#/s/FL/local/12047/p35375` → https://www.jasperfl.gov/ (HTTP 404, since 2026-11-24)
- `#/s/FL/local/12071/p24150` → https://www.fortmyersbeachfl.gov/m/directory (HTTP 503, since 2026-12-08)
- `#/s/FL/local/12086/p49450` → https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials (HTTP 503, since 2026-11-29)
- `#/s/GA/local/13129` → http://www.gordoncounty.org (HTTP 503, since 2026-12-08)
- `#/s/IA/local/19021/p75630` → http://www.stormlake.org/ (HTTP 503, since 2026-12-08)
- `#/s/ID/local/16087/p12520` → https://www.cambridge.id.gov/mayor-city-council (HTTP 404, since 2026-12-04)
- `#/s/IL/local/17031/p23724` → https://www.elmwoodpark.org/ (HTTP 500, since 2026-12-08)
- `#/s/IL/local/17031/p53000` → https://www.vniles.com/223/Mayor-Board-of-Trustees (HTTP 503, since 2026-12-08)
- `#/s/IN/local/18063/p08416` → http://www.brownsburg.org/ (HTTP 503, since 2026-12-08)
- `#/s/KS/local/20027/p14200` → https://cityofcliftonkansas.com/city-business (HTTP 404, since 2026-12-07)
- `#/s/KS/local/20055/p25325` → https://www.garden-city.org/ (HTTP 503, since 2026-12-08)
- `#/s/KS/local/20103/p38650` → https://www.lansingks.org/m/newsflash/home/detail/100 (HTTP 500, since 2026-12-01)
- `#/s/KS/local/20203` → http://www.WichitaCounty.org (HTTP 503, since 2026-12-08)
- `#/s/MA/local/25009/t00937995` → http://www.manchester.ma.us/ (HTTP 503, since 2026-12-08)
- `#/s/MD/local/24031` → https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 (HTTP 404, since 2026-12-01)
- `#/s/MN/local/27003/p01720` → https://www.anokamn.gov/m/directory (HTTP 503, since 2026-12-08)
- `#/s/MN/local/27015` → http://www.co.brown.mn.us (HTTP 500, since 2026-12-08)
- `#/s/MO/local/29099/p17632` → https://www.crystalcitymo.gov/city-council (HTTP 404, since 2026-12-05)
- `#/s/NC/local/37031` → https://www.carteretcountync.gov/ (HTTP 503, since 2026-12-08)
- `#/s/NE/local/31031/p49950` → https://www.valentinene.gov/1209/City-Council (HTTP 503, since 2026-12-08)
- `#/s/NJ/local/34003/p72420` → https://www.tenaflynj.gov/m/newsflash/home/detail/791 (HTTP 503, since 2026-11-27)
- `#/s/NY/local/36103/p02044` → https://www.amityville.gov/m/newsflash/home/detail/323 (HTTP 503, since 2026-11-29)
- `#/s/NY/local/36119/p55530` → https://www.villageofossiningny.gov/environmental-advisory-council (HTTP 404, since 2026-12-07)
- `#/s/OH/local/39093/p40544` → http://www.camdentwp.us/about-kipton-village (HTTP 404, since 2026-11-23)
- `#/s/OH/local/39107/p69540` → http://www.vil.saint-henry.oh.us (HTTP 404, since 2026-11-21)
- `#/s/PA/local/42003/p46256` → http://www.mckeesport-pa.gov/ (HTTP 503, since 2026-12-08)
- `#/s/PA/local/42011/t01165320` → http://www.co.berks.pa.us/Muni/robeson/Pages/ (HTTP 404, since 2026-11-24)
- `#/s/PA/local/42017/t01749120` → http://www.middletownbucks.org (HTTP 404, since 2026-11-11)
- `#/s/SD/local/46135/p73060` → https://www.cityofyankton.org/departments/city-commission/boards-and-committees (HTTP 404, since 2026-12-04)
- `#/s/TN/local/47043/p09880` → http://townofburnstn.net/admin.html (HTTP 404, since 2026-11-21)
- `#/s/TN/local/47185/p70180` → https://www.spartatn.gov/board-mayor-aldermen (HTTP 404, since 2026-12-02)
- `#/s/TX/local/48209/p49600` → https://www.mountaincitytx.gov/contact_0 (HTTP 404, since 2026-12-01)
- `#/s/TX/local/48363/p48684` → http://www.mineralwellstx.gov/ (HTTP 503, since 2026-12-08)
- `#/s/TX/local/48485/p22984` → http://www.electratexas.org/ (HTTP 404, since 2026-11-16)
- `#/s/VA/local/51085/p03368` → https://www.ashlandva.gov/98/Town-Manager (HTTP 503, since 2026-12-08)
- `#/s/VA/local/51161/p81280` → https://www.vintonva.gov/81/Town-Council (HTTP 503, since 2026-12-08)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil/page/notice-public-hearing-city-council-renewal-interim-regulations-related-related-unit (HTTP 404, since 2026-12-02)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil (HTTP 404, since 2026-12-04)
- `#/s/WA/local/53061/p46685` → http://www.ci.monroe.wa.us/ (HTTP 503, since 2026-12-08)
- `#/s/WA/local/53067/p57220` → https://www.cityofrainierwa.org/m/directory (HTTP 503, since 2026-12-08)

## What was covered

- contact-box links checked: 264
- source links checked: 5830
- pages with AI text checked: 564
- taps tested: 804
- federal people: 48
- past presidents: 6
- senators: 200
- positions pages: 32
- state pages: 18
- election views: 8
- election sheets: 16
- candidate rows: 22
- candidate profiles: 44
- in-app links spot-checked: 240
- house members: 120
- governors: 100
- local states: 14
- counties: 14
- local officials: 32
- cities: 14
- state legislators (from city pages): 28
- sign-in screen checked: 2
- constitution pages: 70
- declaration: 2
- federalist papers: 20
- learn/role pages: 16
- bills: 24
- exec orders: 10
- full profiles scanned: 151
- local states scanned: 50
- local AI profiles scanned: 322
- vote totals checked: 328
- officials data age (hours): 132
- last good hourly refresh (hours ago): 1.6
- bills index age (hours): 2
- dead links dropped (no longer in the app): 0
- outbound links known: 28799
- links the app already labels "Website currently down": 592
- outbound links checked: 228
- dead links on the running list: 47
- outbound links OK: 150
- outbound links refused bots (401/403/429, not counted as broken): 22
- cited sources checked: 218301
- banned citations: 1
- app status line: "Live data · checked 8:00 AM"

_Live site: https://knowus.sites.tab.bot/ · generated by `.github/workflows/site-audit.yml`_
