# KnowUS site audit — 2026-12-28 23:04 UTC

**6 high · 7 medium · 55 low** — 868 page visits at 390 px and 360 px phone widths · [this run](https://github.com/knowusadmin/knowus-data/actions/runs/52403638383) (screenshots are in the run's artifacts)

Severity: **high** = a user hits a broken thing (dead tap, error, wrong/stale fact, banned wording, sideways scroll). **medium** = looks wrong or a source link is broken. **low** = worth a look (third-party hiccups, console noise).

## High (6)

### Banned source cited — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `data/candidates/photos.json` | jktforak.com | 1 citation(s) of jktforak.com, which data/sources-policy.json does not allow | — |  |

### Dead tap — 4

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/candidate/house_nc_2_eugene-douglass` | a "Source ↗" | Link is covered by another element: p.small "Vote count: North Carolina State Board of Elections, Official certified results (certified" | 390 | `screenshots/A-390-003-covered.jpg` |
| `#/candidate/house_nc_3_raymond-smith` | a "Source ↗" | Link is covered by another element: p.small "Vote count: North Carolina State Board of Elections, Official certified results (certified" | 390 | `screenshots/A-390-004-covered.jpg` |
| `#/candidate/senate_nc_michael-dublin` | a "Source ↗" | Link is covered by another element: p.small "Vote count: North Carolina State Board of Elections, Official certified results (certified" | 390 | `screenshots/A-390-002-covered.jpg` |
| `#/candidate/senate_nc_shannon-bray` | a "Source ↗" | Link is covered by another element: p.small "Vote count: North Carolina State Board of Elections, Official certified results (certified" | 390 | `screenshots/A-390-001-covered.jpg` |

### Stale data — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/` | officials-meta.json checkedAt 2026-12-22T22:10:03.255Z | The app's "Updated" time is 145 hours old (limit 48) | — |  |

## Medium (7)

### Broken source link — 4

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/CA/local/06037/p44000` | https://mayor.lacity.gov/news/mayor-bass-releases-climate-action-plan-los-angeles | HTTP 404 | — |  |
| `#/s/CA/local/06059/p69000` | https://santa-ana.gov/valerie-amezcua/ | HTTP 404 | — |  |
| `#/s/MD/local/24031` | https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 | HTTP 404 | — |  |
| `#/s/MO/local/29189/p64478` | https://www.cityofstjohn.org/government/city-council/ | HTTP 404 | — |  |

### Source link server error — 3

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/IA/local/19089` | http://www.howard-county.com | HTTP 503 (twice) | — |  |
| `#/s/KY/local/21203` | http://rockcastlecountyfiscalcourt.com/wp/?page_id=604 | HTTP 500 (twice) | — |  |
| `#/s/MI/local/26111/t11138980` | http://www.homertownship.org | HTTP 500 (twice) | — |  |

## Low (55)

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
| `#/s/NY/local/36067` | http://www.ongov.net | No answer within 20 s (may block automated checks) | — |  |
| `#/s/OH/local/39151/t15159850` | http://www.paristwpcom.wpcomstaging.com | No answer within 20 s (may block automated checks) | — |  |

### Website down (app shows "Website currently down") — 51

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/p/B001301/positions` | https://citizensclimatelobby.org/rep-jack-bergman-congressman-climate-conscious-youth/ | HTTP 404 | — |  |
| `#/p/p117/positions` | https://www.janjonesforgeorgia.com/ | HTTP 404 | — |  |
| `#/p/p120/positions` | https://www.gasupreme.us/02-27-2025-nels-peterson-to-become-new-chief-justice/ | HTTP 404 | — |  |
| `#/p/p14/positions` | https://gov.alaska.gov/governor-dunleavy-issues-disaster-declaration-for-wildfires/ | HTTP 404 | — |  |
| `#/p/p229/positions` | https://www.maine.gov/housedems/node/4087 | HTTP 404 | — |  |
| `#/p/p334/positions` | https://ag.nv.gov/News/PR/2019/Attorney_General_Ford_Sworn_in_as_Nevada%E2%80%99s_34th_Attorney_General/ | HTTP 404 | — |  |
| `#/p/S001217/positions` | https://www.rickscott.senate.gov/2024/3/sen-rick-scott-issues-statement-ahead-of-vp-harris-visit-to-parkland | HTTP 404 | — |  |
| `#/p/W000779/positions` | https://www.wyden.senate.gov/priorities/wyden-coats-tax-plan | HTTP 404 | — |  |
| `#/s/AL/local/01087/p77304` | https://www.tuskegeealabama.gov/1194/MayorCouncil | HTTP 404 | — |  |
| `#/s/AR/local/05131/p03640` | https://www.barlingar.gov/board-directors | HTTP 404 | — |  |
| `#/s/CO/local/08005/p24785` | https://www.englewoodco.gov/government/city-council | HTTP 404 | — |  |
| `#/s/CO/local/08081/p20495` | https://townofdinosaur.colorado.gov/divisions/town-council | HTTP 502 | — |  |
| `#/s/CO/local/08081/p20495` | https://townofdinosaur.colorado.gov/ | HTTP 502 | — |  |
| `#/s/FL/local/12047/p77400` | http://www.whitesprings.org | No answer within 20 s | — |  |
| `#/s/FL/local/12086/p49450` | https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials | HTTP 404 | — |  |
| `#/s/IA/local/19031/p86070` | https://www.wiltoniowa.gov/city-offices | HTTP 404 | — |  |
| `#/s/IA/local/19049/p32160` | https://www.grangeriowa.org/city-hall | HTTP 404 | — |  |
| `#/s/IA/local/19049/p62355` | https://www.perryia.org/mayor--council.html | HTTP 404 | — |  |
| `#/s/ID/local/16087/p12520` | https://www.cambridge.id.gov/mayor-city-council | HTTP 404 | — |  |
| `#/s/KS/local/20027/p14200` | https://cityofcliftonkansas.com/city-business | HTTP 404 | — |  |
| `#/s/KS/local/20103/p38650` | https://www.lansingks.org/m/newsflash/home/detail/100 | HTTP 404 | — |  |
| `#/s/MA/local/25015/t01554030` | https://www.plainfield-ma.us/select-board | HTTP 404 | — |  |
| `#/s/MO/local/29029/p71728` | https://www.sunrisebeachmo.gov/board-trustees | HTTP 404 | — |  |
| `#/s/MO/local/29047/p27190` | https://www.gladstone.mo.us/CityGovernment/ | HTTP 404 | — |  |
| `#/s/MO/local/29099/p17632` | https://www.crystalcitymo.gov/city-council | HTTP 404 | — |  |

…and 26 more (all in `latest.json`).

## Dead source links on the running list (57)

Every link here answered 404/410 or a server error; each run re-checks them and drops the ones that work again. Full list: `audit/reports/dead-links.json`.

- `#/p/B001301/positions` → https://citizensclimatelobby.org/rep-jack-bergman-congressman-climate-conscious-youth/ (HTTP 404, since 2026-12-16)
- `#/p/p117/positions` → https://www.janjonesforgeorgia.com/ (HTTP 404, since 2026-11-21)
- `#/p/p120/positions` → https://www.gasupreme.us/02-27-2025-nels-peterson-to-become-new-chief-justice/ (HTTP 404, since 2026-12-02)
- `#/p/p14/positions` → https://gov.alaska.gov/governor-dunleavy-issues-disaster-declaration-for-wildfires/ (HTTP 404, since 2026-12-26)
- `#/p/p229/positions` → https://www.maine.gov/housedems/node/4087 (HTTP 404, since 2026-12-13)
- `#/p/p334/positions` → https://ag.nv.gov/News/PR/2019/Attorney_General_Ford_Sworn_in_as_Nevada%E2%80%99s_34th_Attorney_General/ (HTTP 404, since 2026-12-17)
- `#/p/S001217/positions` → https://www.rickscott.senate.gov/2024/3/sen-rick-scott-issues-statement-ahead-of-vp-harris-visit-to-parkland (HTTP 404, since 2026-12-25)
- `#/p/W000779/positions` → https://www.wyden.senate.gov/priorities/wyden-coats-tax-plan (HTTP 404, since 2026-12-17)
- `#/s/AL/local/01087/p77304` → https://www.tuskegeealabama.gov/1194/MayorCouncil (HTTP 404, since 2026-12-19)
- `#/s/AR/local/05131/p03640` → https://www.barlingar.gov/board-directors (HTTP 404, since 2026-12-21)
- `#/s/CA/local/06037/p44000` → https://mayor.lacity.gov/news/mayor-bass-releases-climate-action-plan-los-angeles (HTTP 404, since 2026-12-28)
- `#/s/CA/local/06059/p69000` → https://santa-ana.gov/valerie-amezcua/ (HTTP 404, since 2026-12-23)
- `#/s/CO/local/08005/p24785` → https://www.englewoodco.gov/government/city-council (HTTP 404, since 2026-12-02)
- `#/s/CO/local/08081/p20495` → https://townofdinosaur.colorado.gov/divisions/town-council (HTTP 502, since 2026-12-05)
- `#/s/CO/local/08081/p20495` → https://townofdinosaur.colorado.gov/ (HTTP 502, since 2026-12-23)
- `#/s/FL/local/12086/p49450` → https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials (HTTP 404, since 2026-11-29)
- `#/s/IA/local/19031/p86070` → https://www.wiltoniowa.gov/city-offices (HTTP 404, since 2026-12-28)
- `#/s/IA/local/19049/p32160` → https://www.grangeriowa.org/city-hall (HTTP 404, since 2026-12-22)
- `#/s/IA/local/19049/p62355` → https://www.perryia.org/mayor--council.html (HTTP 404, since 2026-12-10)
- `#/s/IA/local/19089` → http://www.howard-county.com (HTTP 503, since 2026-12-28)
- `#/s/ID/local/16087/p12520` → https://www.cambridge.id.gov/mayor-city-council (HTTP 404, since 2026-12-04)
- `#/s/KS/local/20027/p14200` → https://cityofcliftonkansas.com/city-business (HTTP 404, since 2026-12-07)
- `#/s/KS/local/20103/p38650` → https://www.lansingks.org/m/newsflash/home/detail/100 (HTTP 404, since 2026-12-01)
- `#/s/KY/local/21203` → http://rockcastlecountyfiscalcourt.com/wp/?page_id=604 (HTTP 500, since 2026-12-28)
- `#/s/MA/local/25015/t01554030` → https://www.plainfield-ma.us/select-board (HTTP 404, since 2026-12-19)
- `#/s/MD/local/24031` → https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 (HTTP 404, since 2026-12-01)
- `#/s/MI/local/26111/t11138980` → http://www.homertownship.org (HTTP 500, since 2026-12-28)
- `#/s/MO/local/29029/p71728` → https://www.sunrisebeachmo.gov/board-trustees (HTTP 404, since 2026-12-28)
- `#/s/MO/local/29047/p27190` → https://www.gladstone.mo.us/CityGovernment/ (HTTP 404, since 2026-12-27)
- `#/s/MO/local/29099/p17632` → https://www.crystalcitymo.gov/city-council (HTTP 404, since 2026-12-05)
- `#/s/MO/local/29189/p64478` → https://www.cityofstjohn.org/government/city-council/ (HTTP 404, since 2026-12-08)
- `#/s/MT/local/30077/p19825` → https://www.cityofdeerlodgemt.gov/council (HTTP 404, since 2026-12-24)
- `#/s/NJ/local/34003/p72420` → https://www.tenaflynj.gov/m/newsflash/home/detail/791 (HTTP 404, since 2026-11-27)
- `#/s/NJ/local/34025/p66330` → https://www.seagirt-nj.gov/borough-council (HTTP 404, since 2026-12-16)
- `#/s/NJ/local/34027/t02749080` → https://www.mountolivetwpnj.org/township-council (HTTP 404, since 2026-12-19)
- `#/s/NY/local/36069/p49429` → https://naplesny.us/village-board-of-trustees/ (HTTP 404, since 2026-12-27)
- `#/s/NY/local/36075/p40200` → https://www.villageoflacona.com/mayor--trustees.html (HTTP 404, since 2026-12-24)
- `#/s/NY/local/36101/t10160653` → https://www.townofrathbone.com/officials/ (HTTP 404, since 2026-12-14)
- `#/s/NY/local/36103/p02044` → https://www.amityville.gov/m/newsflash/home/detail/323 (HTTP 404, since 2026-11-29)
- `#/s/NY/local/36117/p49891` → https://www.villageofnewarkny.gov/mayor-village-board (HTTP 404, since 2026-12-24)
- `#/s/NY/local/36119/p55530` → https://www.villageofossiningny.gov/environmental-advisory-council (HTTP 404, since 2026-12-07)
- `#/s/NY/local/36119/p55530` → https://www.villageofossiningny.gov/board-trustees/pages/mayor-rika-levin (HTTP 404, since 2026-12-20)
- `#/s/OH/local/39093/p40544` → http://www.camdentwp.us/about-kipton-village (HTTP 404, since 2026-11-23)
- `#/s/OH/local/39107/p69540` → http://www.vil.saint-henry.oh.us (HTTP 404, since 2026-11-21)
- `#/s/SD/local/46135/p73060` → https://www.cityofyankton.org/departments/city-commission/boards-and-committees (HTTP 404, since 2026-12-04)
- `#/s/TN/local/47043/p09880` → http://townofburnstn.net/admin.html (HTTP 404, since 2026-11-21)
- `#/s/TN/local/47185/p70180` → https://www.spartatn.gov/board-mayor-aldermen (HTTP 404, since 2026-12-02)
- `#/s/TN/local/47187/p73900` → https://thompsons-station.gov/boards-commissions/board-mayor-alderman (HTTP 404, since 2026-12-28)
- `#/s/TX/local/48209/p49600` → https://www.mountaincitytx.gov/contact_0 (HTTP 404, since 2026-12-01)
- `#/s/TX/local/48485/p22984` → http://www.electratexas.org/ (HTTP 404, since 2026-11-16)
- `#/s/VA/local/51067/p08584` → https://www.boonesmillva.gov/council-and-staff (HTTP 404, since 2026-12-16)
- `#/s/WA/local/53011/p79975` → https://www.townofyacolt.com/general/page/town-government (HTTP 404, since 2026-12-25)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil (HTTP 404, since 2026-12-04)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil/page/notice-public-hearing-city-council-renewal-interim-regulations-related-related-unit (HTTP 404, since 2026-12-02)
- `#/s/WA/local/53047/p73080` → https://townoftwisp.com/government/town_council/index.php (HTTP 404, since 2026-12-28)
- `#/s/WA/local/53049/p40070` → https://www.longbeachwa.gov/mayor-council (HTTP 404, since 2026-12-18)
- `#/s/WV/local/54047/p43780` → https://kimball.wv.gov/local-gov/Pages/Meet-the-Town-Council.aspx (HTTP 404, since 2026-12-13)

## What was covered

- contact-box links checked: 258
- source links checked: 5930
- pages with AI text checked: 568
- taps tested: 824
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
- local officials: 38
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
- vote totals checked: 767
- officials data age (hours): 145
- bills index age (hours): 0
- dead links dropped (no longer in the app): 0
- outbound links known: 28800
- links the app already labels "Website currently down": 859
- outbound links checked: 252
- dead links on the running list: 57
- outbound links OK: 176
- outbound links refused bots (401/403/429, not counted as broken): 16
- cited sources checked: 219267
- banned citations: 1
- app status line: "Live data · checked 10:57 PM"

_Live site: https://knowus.sites.tab.bot/ · generated by `.github/workflows/site-audit.yml`_
