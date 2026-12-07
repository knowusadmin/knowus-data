# KnowUS site audit — 2026-12-07 08:27 UTC

**4 high · 5 medium · 34 low** — 860 page visits at 390 px and 360 px phone widths · [this run](https://github.com/knowusadmin/knowus-data/actions/runs/47779285174) (screenshots are in the run's artifacts)

Severity: **high** = a user hits a broken thing (dead tap, error, wrong/stale fact, banned wording, sideways scroll). **medium** = looks wrong or a source link is broken. **low** = worth a look (third-party hiccups, console noise).

## High (4)

### Banned source cited — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `data/candidates/photos.json` | jktforak.com | 1 citation(s) of jktforak.com, which data/sources-policy.json does not allow | — |  |

### Dead tap — 2

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/candidate/gov_az_teri-hourihan` | a "Source ↗" | Link is covered by another element: p.small "Vote count: Arizona Secretary of State (official results portal on app.enhancedvoting.com)" | 360 | `screenshots/A-360-002-covered.jpg` |
| `#/candidate/gov_az_unofficial-in` | a "Source ↗" | Link is covered by another element: p.small "Vote count: Arizona Secretary of State (official results portal on app.enhancedvoting.com)" | 360 | `screenshots/A-360-001-covered.jpg` |

### Stale data — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/` | officials-meta.json checkedAt 2026-12-02T20:24:44.774Z | The app's "Updated" time is 108 hours old (limit 48) | — |  |

## Medium (5)

### Broken source link — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/MD/local/24031` | https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 | HTTP 404 | — |  |

### Source link server error — 4

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/CO/local/08123/p69150` | http://www.townofseverance.org | HTTP 503 (twice) | — |  |
| `#/s/IL/local/17031/p48892` | http://villageofmidlothian.net/ | HTTP 503 (twice) | — |  |
| `#/s/OH/local/39153/t15318658` | https://www.copley.oh.us/ | HTTP 503 (twice) | — |  |
| `#/s/PA/local/42091/t09179256` | http://www.uprov-montco.org | HTTP 503 (twice) | — |  |

## Low (34)

### Console error — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `(start)` |  | requestStorageAccess: Permission denied. | 360/390 |  |

### Failed network request — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `(start)` | https://content-firebaseappcheck.googleapis.com/v1/projects/knowus-6b767/apps/1:250914929257:web:51f258f30e98de6bff40f8:exchangeRecaptchaEnt | HTTP 403 | 360/390 |  |

### Source link unreachable — 4

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/CA/local/06047/p19612` | https://www.cityofdospalos.org | No answer within 20 s (may block automated checks) | — |  |
| `#/s/IA/local/19005` | http://www.co.allamakee.ia.us | No answer within 20 s (may block automated checks) | — |  |
| `#/s/IA/local/19005/p82740` | https://www.cityofwaukon.com/waukon-city-hall | No answer within 20 s (may block automated checks) | — |  |
| `#/s/NJ/local/34025/p66240` | https://www.seabrightnj.org/sbnj/#gsc.tab=0 | No answer within 20 s (may block automated checks) | — |  |

### Website down (app shows "Website currently down") — 28

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/p/p117/positions` | https://www.janjonesforgeorgia.com/ | HTTP 404 | — |  |
| `#/p/p120/positions` | https://www.gasupreme.us/02-27-2025-nels-peterson-to-become-new-chief-justice/ | HTTP 404 | — |  |
| `#/s/AR/local/05007/p05320` | https://www.bentonville.ar.gov/m/newsflash/home/detail/1483 | HTTP 404 | — |  |
| `#/s/CO/local/08005/p24785` | https://www.englewoodco.gov/government/city-council | HTTP 404 | — |  |
| `#/s/CO/local/08081/p20495` | https://townofdinosaur.colorado.gov/divisions/town-council | HTTP 502 | — |  |
| `#/s/FL/local/12047/p35375` | https://www.jasperfl.gov/ | HTTP 404 | — |  |
| `#/s/FL/local/12061/p33600` | http://www.irshores.com | HTTP 522 | — |  |
| `#/s/FL/local/12086/p49450` | https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials | HTTP 404 | — |  |
| `#/s/ID/local/16087/p12520` | https://www.cambridge.id.gov/mayor-city-council | HTTP 404 | — |  |
| `#/s/KS/local/20103/p38650` | https://www.lansingks.org/m/newsflash/home/detail/100 | HTTP 404 | — |  |
| `#/s/MO/local/29099/p17632` | https://www.crystalcitymo.gov/city-council | HTTP 404 | — |  |
| `#/s/NJ/local/34003/p40680` | https://www.littleferrynj.org/content/121/default.aspx | HTTP 404 | — |  |
| `#/s/NJ/local/34003/p72420` | https://www.tenaflynj.gov/m/newsflash/home/detail/791 | HTTP 503 | — |  |
| `#/s/NJ/local/34025/p21570` | https://www.englishtownnj.com/team-2 | HTTP 404 | — |  |
| `#/s/NY/local/36103/p02044` | https://www.amityville.gov/m/newsflash/home/detail/323 | HTTP 404 | — |  |
| `#/s/OH/local/39093/p40544` | http://www.camdentwp.us/about-kipton-village | HTTP 404 | — |  |
| `#/s/OH/local/39107/p69540` | http://www.vil.saint-henry.oh.us | HTTP 404 | — |  |
| `#/s/PA/local/42011/t01165320` | http://www.co.berks.pa.us/Muni/robeson/Pages/ | HTTP 404 | — |  |
| `#/s/PA/local/42017/t01749120` | http://www.middletownbucks.org | HTTP 404 | — |  |
| `#/s/PA/local/42029/t02921480` | http://www.eastmarlborough.org | HTTP 511 | — |  |
| `#/s/SD/local/46135/p73060` | https://www.cityofyankton.org/departments/city-commission/boards-and-committees | HTTP 404 | — |  |
| `#/s/TN/local/47043/p09880` | http://townofburnstn.net/admin.html | HTTP 404 | — |  |
| `#/s/TN/local/47185/p70180` | https://www.spartatn.gov/board-mayor-aldermen | HTTP 404 | — |  |
| `#/s/TX/local/48209/p49600` | https://www.mountaincitytx.gov/contact_0 | HTTP 404 | — |  |
| `#/s/TX/local/48485/p22984` | http://www.electratexas.org/ | HTTP 404 | — |  |

…and 3 more (all in `latest.json`).

## Dead source links on the running list (33)

Every link here answered 404/410 or a server error; each run re-checks them and drops the ones that work again. Full list: `audit/reports/dead-links.json`.

- `#/p/p117/positions` → https://www.janjonesforgeorgia.com/ (HTTP 404, since 2026-11-21)
- `#/p/p120/positions` → https://www.gasupreme.us/02-27-2025-nels-peterson-to-become-new-chief-justice/ (HTTP 404, since 2026-12-02)
- `#/s/AR/local/05007/p05320` → https://www.bentonville.ar.gov/m/newsflash/home/detail/1483 (HTTP 404, since 2026-12-05)
- `#/s/CO/local/08005/p24785` → https://www.englewoodco.gov/government/city-council (HTTP 404, since 2026-12-02)
- `#/s/CO/local/08081/p20495` → https://townofdinosaur.colorado.gov/divisions/town-council (HTTP 502, since 2026-12-05)
- `#/s/CO/local/08123/p69150` → http://www.townofseverance.org (HTTP 503, since 2026-12-07)
- `#/s/FL/local/12047/p35375` → https://www.jasperfl.gov/ (HTTP 404, since 2026-11-24)
- `#/s/FL/local/12061/p33600` → http://www.irshores.com (HTTP 522, since 2026-11-23)
- `#/s/FL/local/12086/p49450` → https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials (HTTP 404, since 2026-11-29)
- `#/s/ID/local/16087/p12520` → https://www.cambridge.id.gov/mayor-city-council (HTTP 404, since 2026-12-04)
- `#/s/IL/local/17031/p48892` → http://villageofmidlothian.net/ (HTTP 503, since 2026-12-07)
- `#/s/KS/local/20103/p38650` → https://www.lansingks.org/m/newsflash/home/detail/100 (HTTP 404, since 2026-12-01)
- `#/s/MD/local/24031` → https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 (HTTP 404, since 2026-12-01)
- `#/s/MO/local/29099/p17632` → https://www.crystalcitymo.gov/city-council (HTTP 404, since 2026-12-05)
- `#/s/NJ/local/34003/p40680` → https://www.littleferrynj.org/content/121/default.aspx (HTTP 404, since 2026-12-07)
- `#/s/NJ/local/34003/p72420` → https://www.tenaflynj.gov/m/newsflash/home/detail/791 (HTTP 503, since 2026-11-27)
- `#/s/NJ/local/34025/p21570` → https://www.englishtownnj.com/team-2 (HTTP 404, since 2026-12-04)
- `#/s/NY/local/36103/p02044` → https://www.amityville.gov/m/newsflash/home/detail/323 (HTTP 404, since 2026-11-29)
- `#/s/OH/local/39093/p40544` → http://www.camdentwp.us/about-kipton-village (HTTP 404, since 2026-11-23)
- `#/s/OH/local/39107/p69540` → http://www.vil.saint-henry.oh.us (HTTP 404, since 2026-11-21)
- `#/s/OH/local/39153/t15318658` → https://www.copley.oh.us/ (HTTP 503, since 2026-12-07)
- `#/s/PA/local/42011/t01165320` → http://www.co.berks.pa.us/Muni/robeson/Pages/ (HTTP 404, since 2026-11-24)
- `#/s/PA/local/42017/t01749120` → http://www.middletownbucks.org (HTTP 404, since 2026-11-11)
- `#/s/PA/local/42029/t02921480` → http://www.eastmarlborough.org (HTTP 511, since 2026-12-01)
- `#/s/PA/local/42091/t09179256` → http://www.uprov-montco.org (HTTP 503, since 2026-12-07)
- `#/s/SD/local/46135/p73060` → https://www.cityofyankton.org/departments/city-commission/boards-and-committees (HTTP 404, since 2026-12-04)
- `#/s/TN/local/47043/p09880` → http://townofburnstn.net/admin.html (HTTP 404, since 2026-11-21)
- `#/s/TN/local/47185/p70180` → https://www.spartatn.gov/board-mayor-aldermen (HTTP 404, since 2026-12-02)
- `#/s/TX/local/48209/p49600` → https://www.mountaincitytx.gov/contact_0 (HTTP 404, since 2026-12-01)
- `#/s/TX/local/48485/p22984` → http://www.electratexas.org/ (HTTP 404, since 2026-11-16)
- `#/s/UT/local/49011/p74480` → https://sunsetut.gov/mayor-and-city-council/ (HTTP 404, since 2026-12-02)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil (HTTP 404, since 2026-12-04)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil/page/notice-public-hearing-city-council-renewal-interim-regulations-related-related-unit (HTTP 404, since 2026-12-02)

## What was covered

- contact-box links checked: 252
- source links checked: 5988
- pages with AI text checked: 566
- taps tested: 806
- federal people: 48
- past presidents: 6
- senators: 200
- positions pages: 32
- state pages: 18
- election views: 8
- election sheets: 16
- candidate rows: 20
- candidate profiles: 40
- in-app links spot-checked: 240
- house members: 120
- governors: 100
- local states: 14
- counties: 14
- local officials: 34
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
- officials data age (hours): 108
- last good hourly refresh (hours ago): 1.6
- bills index age (hours): 2
- dead links dropped (no longer in the app): 0
- outbound links known: 29126
- links the app already labels "Website currently down": 733
- outbound links checked: 229
- dead links on the running list: 33
- outbound links OK: 174
- outbound links refused bots (401/403/429, not counted as broken): 18
- cited sources checked: 218301
- banned citations: 1
- app status line: "Live data · checked 8:20 AM"

_Live site: https://knowus.sites.tab.bot/ · generated by `.github/workflows/site-audit.yml`_
