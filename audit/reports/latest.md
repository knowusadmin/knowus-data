# KnowUS site audit — 2026-12-10 23:37 UTC

**5 high · 5 medium · 29 low** — 862 page visits at 390 px and 360 px phone widths · [this run](https://github.com/knowusadmin/knowus-data/actions/runs/48672808073) (screenshots are in the run's artifacts)

Severity: **high** = a user hits a broken thing (dead tap, error, wrong/stale fact, banned wording, sideways scroll). **medium** = looks wrong or a source link is broken. **low** = worth a look (third-party hiccups, console noise).

## High (5)

### Banned source cited — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `data/candidates/photos.json` | jktforak.com | 1 citation(s) of jktforak.com, which data/sources-policy.json does not allow | — |  |

### Dead tap — 2

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/candidate/gov_az_alice-novoa` | a "Source ↗" | Link is covered by another element: p.small "Vote count: Arizona Secretary of State (official results portal on app.enhancedvoting.com)" | 360 | `screenshots/A-360-001-covered.jpg` |
| `#/candidate/gov_az_unassigned-in` | a "Source ↗" | Link is covered by another element: p.small "Vote count: Arizona Secretary of State (official results portal on app.enhancedvoting.com)" | 360 | `screenshots/A-360-002-covered.jpg` |

### Hourly refresh failing — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `(GitHub Actions)` | refresh.yml | Last successful run was 16 hours ago | — |  |

### Stale data — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/` | officials-meta.json checkedAt 2026-12-02T20:24:44.774Z | The app's "Updated" time is 195 hours old (limit 48) | — |  |

## Medium (5)

### Broken source link — 4

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/KS/local/20027/p14200` | https://cityofcliftonkansas.com/city-business | HTTP 404 | — |  |
| `#/s/MD/local/24031` | https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 | HTTP 404 | — |  |
| `#/s/MO/local/29189/p64478` | https://www.cityofstjohn.org/government/city-council/ | HTTP 404 | — |  |
| `#/s/NY/local/36119/p55530` | https://www.villageofossiningny.gov/environmental-advisory-council | HTTP 404 | — |  |

### Source link server error — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/IN/local/18077/p45990` | http://madison-in.gov/ | HTTP 500 (twice) | — |  |

## Low (29)

### Console error — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `(start)` |  | requestStorageAccess: Permission denied. | 360/390 |  |

### Failed network request — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `(start)` | https://content-firebaseappcheck.googleapis.com/v1/projects/knowus-6b767/apps/1:250914929257:web:51f258f30e98de6bff40f8:exchangeRecaptchaEnt | HTTP 403 | 360/390 |  |

### Source link unreachable — 2

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/NJ/local/34021/p60900` | https://princetonnj.gov | No answer within 20 s (may block automated checks) | — |  |
| `#/s/NY/local/36113/t11378300` | https://warrensburgny.gov/directory/town-board-members/ | No answer within 20 s (may block automated checks) | — |  |

### Website down (app shows "Website currently down") — 25

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/p/p117/positions` | https://www.janjonesforgeorgia.com/ | HTTP 404 | — |  |
| `#/p/p120/positions` | https://www.gasupreme.us/02-27-2025-nels-peterson-to-become-new-chief-justice/ | HTTP 404 | — |  |
| `#/s/CO/local/08005/p24785` | https://www.englewoodco.gov/government/city-council | HTTP 404 | — |  |
| `#/s/CO/local/08081/p20495` | https://townofdinosaur.colorado.gov/divisions/town-council | HTTP 502 | — |  |
| `#/s/FL/local/12047/p35375` | https://www.jasperfl.gov/blank-2-1-1-3-2 | HTTP 404 | — |  |
| `#/s/FL/local/12047/p35375` | https://www.jasperfl.gov/ | HTTP 404 | — |  |
| `#/s/FL/local/12086/p49450` | https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials | HTTP 404 | — |  |
| `#/s/IA/local/19049/p62355` | https://www.perryia.org/mayor--council.html | HTTP 404 | — |  |
| `#/s/ID/local/16087/p12520` | https://www.cambridge.id.gov/mayor-city-council | HTTP 404 | — |  |
| `#/s/KS/local/20103/p38650` | https://www.lansingks.org/m/newsflash/home/detail/100 | HTTP 404 | — |  |
| `#/s/MO/local/29099/p17632` | https://www.crystalcitymo.gov/city-council | HTTP 404 | — |  |
| `#/s/NJ/local/34003/p72420` | https://www.tenaflynj.gov/m/newsflash/home/detail/791 | HTTP 404 | — |  |
| `#/s/NY/local/36103/p02044` | https://www.amityville.gov/m/newsflash/home/detail/323 | HTTP 404 | — |  |
| `#/s/OH/local/39093/p40544` | http://www.camdentwp.us/about-kipton-village | HTTP 404 | — |  |
| `#/s/OH/local/39107/p69540` | http://www.vil.saint-henry.oh.us | HTTP 404 | — |  |
| `#/s/OH/local/39135/p24234` | http://www.eatonoh.org/ | HTTP 404 | — |  |
| `#/s/PA/local/42011/t01165320` | http://www.co.berks.pa.us/Muni/robeson/Pages/ | HTTP 404 | — |  |
| `#/s/PA/local/42017/t01749120` | http://www.middletownbucks.org | HTTP 404 | — |  |
| `#/s/SD/local/46135/p73060` | https://www.cityofyankton.org/departments/city-commission/boards-and-committees | HTTP 404 | — |  |
| `#/s/TN/local/47043/p09880` | http://townofburnstn.net/admin.html | HTTP 404 | — |  |
| `#/s/TN/local/47185/p70180` | https://www.spartatn.gov/board-mayor-aldermen | HTTP 404 | — |  |
| `#/s/TX/local/48209/p49600` | https://www.mountaincitytx.gov/contact_0 | HTTP 404 | — |  |
| `#/s/TX/local/48485/p22984` | http://www.electratexas.org/ | HTTP 404 | — |  |
| `#/s/WA/local/53033/p45005` | https://www.mercerisland.gov/citycouncil/page/notice-public-hearing-city-council-renewal-interim-regulations-related-related-unit | HTTP 404 | — |  |
| `#/s/WA/local/53033/p45005` | https://www.mercerisland.gov/citycouncil | HTTP 404 | — |  |

## Dead source links on the running list (30)

Every link here answered 404/410 or a server error; each run re-checks them and drops the ones that work again. Full list: `audit/reports/dead-links.json`.

- `#/p/p117/positions` → https://www.janjonesforgeorgia.com/ (HTTP 404, since 2026-11-21)
- `#/p/p120/positions` → https://www.gasupreme.us/02-27-2025-nels-peterson-to-become-new-chief-justice/ (HTTP 404, since 2026-12-02)
- `#/s/CO/local/08005/p24785` → https://www.englewoodco.gov/government/city-council (HTTP 404, since 2026-12-02)
- `#/s/CO/local/08081/p20495` → https://townofdinosaur.colorado.gov/divisions/town-council (HTTP 502, since 2026-12-05)
- `#/s/FL/local/12047/p35375` → https://www.jasperfl.gov/blank-2-1-1-3-2 (HTTP 404, since 2026-12-09)
- `#/s/FL/local/12047/p35375` → https://www.jasperfl.gov/ (HTTP 404, since 2026-11-24)
- `#/s/FL/local/12086/p49450` → https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials (HTTP 404, since 2026-11-29)
- `#/s/IA/local/19049/p62355` → https://www.perryia.org/mayor--council.html (HTTP 404, since 2026-12-10)
- `#/s/ID/local/16087/p12520` → https://www.cambridge.id.gov/mayor-city-council (HTTP 404, since 2026-12-04)
- `#/s/IN/local/18077/p45990` → http://madison-in.gov/ (HTTP 500, since 2026-12-10)
- `#/s/KS/local/20027/p14200` → https://cityofcliftonkansas.com/city-business (HTTP 404, since 2026-12-07)
- `#/s/KS/local/20103/p38650` → https://www.lansingks.org/m/newsflash/home/detail/100 (HTTP 404, since 2026-12-01)
- `#/s/MD/local/24031` → https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 (HTTP 404, since 2026-12-01)
- `#/s/MO/local/29099/p17632` → https://www.crystalcitymo.gov/city-council (HTTP 404, since 2026-12-05)
- `#/s/MO/local/29189/p64478` → https://www.cityofstjohn.org/government/city-council/ (HTTP 404, since 2026-12-08)
- `#/s/NJ/local/34003/p72420` → https://www.tenaflynj.gov/m/newsflash/home/detail/791 (HTTP 404, since 2026-11-27)
- `#/s/NY/local/36103/p02044` → https://www.amityville.gov/m/newsflash/home/detail/323 (HTTP 404, since 2026-11-29)
- `#/s/NY/local/36119/p55530` → https://www.villageofossiningny.gov/environmental-advisory-council (HTTP 404, since 2026-12-07)
- `#/s/OH/local/39093/p40544` → http://www.camdentwp.us/about-kipton-village (HTTP 404, since 2026-11-23)
- `#/s/OH/local/39107/p69540` → http://www.vil.saint-henry.oh.us (HTTP 404, since 2026-11-21)
- `#/s/OH/local/39135/p24234` → http://www.eatonoh.org/ (HTTP 404, since 2026-12-10)
- `#/s/PA/local/42011/t01165320` → http://www.co.berks.pa.us/Muni/robeson/Pages/ (HTTP 404, since 2026-11-24)
- `#/s/PA/local/42017/t01749120` → http://www.middletownbucks.org (HTTP 404, since 2026-11-11)
- `#/s/SD/local/46135/p73060` → https://www.cityofyankton.org/departments/city-commission/boards-and-committees (HTTP 404, since 2026-12-04)
- `#/s/TN/local/47043/p09880` → http://townofburnstn.net/admin.html (HTTP 404, since 2026-11-21)
- `#/s/TN/local/47185/p70180` → https://www.spartatn.gov/board-mayor-aldermen (HTTP 404, since 2026-12-02)
- `#/s/TX/local/48209/p49600` → https://www.mountaincitytx.gov/contact_0 (HTTP 404, since 2026-12-01)
- `#/s/TX/local/48485/p22984` → http://www.electratexas.org/ (HTTP 404, since 2026-11-16)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil/page/notice-public-hearing-city-council-renewal-interim-regulations-related-related-unit (HTTP 404, since 2026-12-02)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil (HTTP 404, since 2026-12-04)

## What was covered

- contact-box links checked: 238
- source links checked: 5886
- pages with AI text checked: 572
- taps tested: 818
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
- local officials: 40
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
- officials data age (hours): 195
- last good hourly refresh (hours ago): 15.7
- bills index age (hours): 16
- dead links dropped (no longer in the app): 0
- outbound links known: 28722
- links the app already labels "Website currently down": 1012
- outbound links checked: 228
- dead links on the running list: 30
- outbound links OK: 173
- outbound links refused bots (401/403/429, not counted as broken): 23
- cited sources checked: 218301
- banned citations: 1
- app status line: "Live data · checked 11:30 PM"

_Live site: https://knowus.sites.tab.bot/ · generated by `.github/workflows/site-audit.yml`_
