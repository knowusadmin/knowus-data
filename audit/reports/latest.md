# KnowUS site audit — 2026-12-27 06:36 UTC

**3 high · 59 medium · 4 low** — 852 page visits at 390 px and 360 px phone widths · [this run](https://github.com/knowusadmin/knowus-data/actions/runs/52069025101) (screenshots are in the run's artifacts)

Severity: **high** = a user hits a broken thing (dead tap, error, wrong/stale fact, banned wording, sideways scroll). **medium** = looks wrong or a source link is broken. **low** = worth a look (third-party hiccups, console noise).

## High (3)

### Banned source cited — 1

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `data/candidates/photos.json` | jktforak.com | 1 citation(s) of jktforak.com, which data/sources-policy.json does not allow | — |  |

### Stale data — 2

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/` | Live data · checked 6:29 AM | "Updated" time is 104 hours old (limit 48) | 360 |  |
| `#/` |  | officials-meta.json unreadable (HTTP 503) | — |  |

## Medium (59)

### Broken source link — 46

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
| `#/s/CA/local/06059/p69000` | https://santa-ana.gov/valerie-amezcua/ | HTTP 404 | — |  |
| `#/s/CO/local/08005/p24785` | https://www.englewoodco.gov/government/city-council | HTTP 404 | — |  |
| `#/s/FL/local/12086/p49450` | https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials | HTTP 404 | — |  |
| `#/s/IA/local/19049/p32160` | https://www.grangeriowa.org/city-hall | HTTP 404 | — |  |
| `#/s/IA/local/19049/p62355` | https://www.perryia.org/mayor--council.html | HTTP 404 | — |  |
| `#/s/ID/local/16087/p12520` | https://www.cambridge.id.gov/mayor-city-council | HTTP 404 | — |  |
| `#/s/KS/local/20027/p14200` | https://cityofcliftonkansas.com/city-business | HTTP 404 | — |  |
| `#/s/KS/local/20103/p38650` | https://www.lansingks.org/m/newsflash/home/detail/100 | HTTP 404 | — |  |
| `#/s/MA/local/25015/t01554030` | https://www.plainfield-ma.us/select-board | HTTP 404 | — |  |
| `#/s/MD/local/24031` | https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 | HTTP 404 | — |  |
| `#/s/MO/local/29099/p17632` | https://www.crystalcitymo.gov/city-council | HTTP 404 | — |  |
| `#/s/MO/local/29189/p64478` | https://www.cityofstjohn.org/government/city-council/ | HTTP 404 | — |  |
| `#/s/MT/local/30077/p19825` | https://www.cityofdeerlodgemt.gov/council | HTTP 404 | — |  |
| `#/s/NJ/local/34003/p72420` | https://www.tenaflynj.gov/m/newsflash/home/detail/791 | HTTP 404 | — |  |
| `#/s/NJ/local/34025/p66330` | https://www.seagirt-nj.gov/borough-council | HTTP 404 | — |  |
| `#/s/NJ/local/34027/t02749080` | https://www.mountolivetwpnj.org/township-council | HTTP 404 | — |  |
| `#/s/NY/local/36075/p40200` | https://www.villageoflacona.com/mayor--trustees.html | HTTP 404 | — |  |
| `#/s/NY/local/36101/t10160653` | https://www.townofrathbone.com/officials/ | HTTP 404 | — |  |
| `#/s/NY/local/36103/p02044` | https://www.amityville.gov/m/newsflash/home/detail/323 | HTTP 404 | — |  |
| `#/s/NY/local/36117/p49891` | https://www.villageofnewarkny.gov/mayor-village-board | HTTP 404 | — |  |
| `#/s/NY/local/36119/p55530` | https://www.villageofossiningny.gov/environmental-advisory-council | HTTP 404 | — |  |
| `#/s/NY/local/36119/p55530` | https://www.villageofossiningny.gov/board-trustees/pages/mayor-rika-levin | HTTP 404 | — |  |
| `#/s/OH/local/39093/p40544` | http://www.camdentwp.us/about-kipton-village | HTTP 404 | — |  |
| `#/s/OH/local/39107/p69540` | http://www.vil.saint-henry.oh.us | HTTP 404 | — |  |
| `#/s/SD/local/46135/p73060` | https://www.cityofyankton.org/departments/city-commission/boards-and-committees | HTTP 404 | — |  |
| `#/s/TN/local/47043/p09880` | http://townofburnstn.net/admin.html | HTTP 404 | — |  |
| `#/s/TN/local/47185/p70180` | https://www.spartatn.gov/board-mayor-aldermen | HTTP 404 | — |  |
| `#/s/TX/local/48157/p48804` | https://www.missouricitytx.gov/m/newsflash/home/detail/1650 | HTTP 404 | — |  |
| `#/s/TX/local/48209/p49600` | https://www.mountaincitytx.gov/contact_0 | HTTP 404 | — |  |
| `#/s/TX/local/48485/p22984` | http://www.electratexas.org/ | HTTP 404 | — |  |
| `#/s/VA/local/51067/p08584` | https://www.boonesmillva.gov/council-and-staff | HTTP 404 | — |  |
| `#/s/WA/local/53011/p79975` | https://www.townofyacolt.com/general/page/town-government | HTTP 404 | — |  |
| `#/s/WA/local/53033/p45005` | https://www.mercerisland.gov/citycouncil | HTTP 404 | — |  |
| `#/s/WA/local/53033/p45005` | https://www.mercerisland.gov/citycouncil/page/notice-public-hearing-city-council-renewal-interim-regulations-related-related-unit | HTTP 404 | — |  |
| `#/s/WA/local/53049/p40070` | https://www.longbeachwa.gov/mayor-council | HTTP 404 | — |  |
| `#/s/WV/local/54047/p43780` | https://kimball.wv.gov/local-gov/Pages/Meet-the-Town-Council.aspx | HTTP 404 | — |  |

### Failed network request — 11

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `(start)` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/sources-policy.json | HTTP 503 | 360 |  |
| `(start)` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/candidates/index.json | HTTP 503 | 360 |  |
| `(start)` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/links-down.json | HTTP 503 | 360 |  |
| `(start)` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/last-check.json | HTTP 503 | 360 |  |
| `#/` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/elections/election-official.json | HTTP 503 | 360 |  |
| `#/bills` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/bills/sponsor-ids.json | HTTP 503 | 360 |  |
| `#/candidate/gov_al_doug-jones` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/candidates/c/gov_al_doug-jones.json | HTTP 503 | 360 |  |
| `#/candidate/gov_ny_bruce-blakeman` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/candidates/c/gov_ny_bruce-blakeman.json | HTTP 503 | 360 |  |
| `#/candidate/house_in_5_ford` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/candidates/c/house_in_5_ford.json | HTTP 503 | 360 |  |
| `#/candidate/mayor_lexington-ky_linda-gorton` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/candidates/c/mayor_lexington-ky_linda-gorton.json | HTTP 503 | 360 |  |
| `#/candidate/senate_oh_sherrod-brown` | https://raw.githubusercontent.com/knowusadmin/knowus-data/main/data/candidates/c/senate_oh_sherrod-brown.json | HTTP 503 | 360 |  |

### Source link server error — 2

| Route | Element | Problem | Width | Screenshot |
|---|---|---|---|---|
| `#/s/CO/local/08081/p20495` | https://townofdinosaur.colorado.gov/divisions/town-council | HTTP 502 (twice) | — |  |
| `#/s/CO/local/08081/p20495` | https://townofdinosaur.colorado.gov/ | HTTP 502 (twice) | — |  |

## Low (4)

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
| `#/s/ID/local/16037/p49240` | http://mackayidaho-city.com | No answer within 20 s (may block automated checks) | — |  |
| `#/s/MN/local/27163/t16369520` | http://www.westlakeland.govoffice2.com | No answer within 20 s (may block automated checks) | — |  |

## Dead source links on the running list (48)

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
- `#/s/CA/local/06059/p69000` → https://santa-ana.gov/valerie-amezcua/ (HTTP 404, since 2026-12-23)
- `#/s/CO/local/08005/p24785` → https://www.englewoodco.gov/government/city-council (HTTP 404, since 2026-12-02)
- `#/s/CO/local/08081/p20495` → https://townofdinosaur.colorado.gov/divisions/town-council (HTTP 502, since 2026-12-05)
- `#/s/CO/local/08081/p20495` → https://townofdinosaur.colorado.gov/ (HTTP 502, since 2026-12-23)
- `#/s/FL/local/12086/p49450` → https://www.northmiamifl.gov/1401/North-Miami-Elected-Officials (HTTP 404, since 2026-11-29)
- `#/s/IA/local/19049/p32160` → https://www.grangeriowa.org/city-hall (HTTP 404, since 2026-12-22)
- `#/s/IA/local/19049/p62355` → https://www.perryia.org/mayor--council.html (HTTP 404, since 2026-12-10)
- `#/s/ID/local/16087/p12520` → https://www.cambridge.id.gov/mayor-city-council (HTTP 404, since 2026-12-04)
- `#/s/KS/local/20027/p14200` → https://cityofcliftonkansas.com/city-business (HTTP 404, since 2026-12-07)
- `#/s/KS/local/20103/p38650` → https://www.lansingks.org/m/newsflash/home/detail/100 (HTTP 404, since 2026-12-01)
- `#/s/MA/local/25015/t01554030` → https://www.plainfield-ma.us/select-board (HTTP 404, since 2026-12-19)
- `#/s/MD/local/24031` → https://www2.montgomerycountymd.gov/mcgportalapps/Press_Detail.aspx?Item_ID=48397 (HTTP 404, since 2026-12-01)
- `#/s/MO/local/29099/p17632` → https://www.crystalcitymo.gov/city-council (HTTP 404, since 2026-12-05)
- `#/s/MO/local/29189/p64478` → https://www.cityofstjohn.org/government/city-council/ (HTTP 404, since 2026-12-08)
- `#/s/MT/local/30077/p19825` → https://www.cityofdeerlodgemt.gov/council (HTTP 404, since 2026-12-24)
- `#/s/NJ/local/34003/p72420` → https://www.tenaflynj.gov/m/newsflash/home/detail/791 (HTTP 404, since 2026-11-27)
- `#/s/NJ/local/34025/p66330` → https://www.seagirt-nj.gov/borough-council (HTTP 404, since 2026-12-16)
- `#/s/NJ/local/34027/t02749080` → https://www.mountolivetwpnj.org/township-council (HTTP 404, since 2026-12-19)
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
- `#/s/TX/local/48157/p48804` → https://www.missouricitytx.gov/m/newsflash/home/detail/1650 (HTTP 404, since 2026-12-21)
- `#/s/TX/local/48209/p49600` → https://www.mountaincitytx.gov/contact_0 (HTTP 404, since 2026-12-01)
- `#/s/TX/local/48485/p22984` → http://www.electratexas.org/ (HTTP 404, since 2026-11-16)
- `#/s/VA/local/51067/p08584` → https://www.boonesmillva.gov/council-and-staff (HTTP 404, since 2026-12-16)
- `#/s/WA/local/53011/p79975` → https://www.townofyacolt.com/general/page/town-government (HTTP 404, since 2026-12-25)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil (HTTP 404, since 2026-12-04)
- `#/s/WA/local/53033/p45005` → https://www.mercerisland.gov/citycouncil/page/notice-public-hearing-city-council-renewal-interim-regulations-related-related-unit (HTTP 404, since 2026-12-02)
- `#/s/WA/local/53049/p40070` → https://www.longbeachwa.gov/mayor-council (HTTP 404, since 2026-12-18)
- `#/s/WV/local/54047/p43780` → https://kimball.wv.gov/local-gov/Pages/Meet-the-Town-Council.aspx (HTTP 404, since 2026-12-13)

## What was covered

- contact-box links checked: 200
- source links checked: 5805
- pages with AI text checked: 560
- taps tested: 794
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
- local officials: 30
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
- last good hourly refresh (hours ago): 0.5
- dead links dropped (no longer in the app): 0
- outbound links known: 28726
- links the app already labels "Website currently down": 0
- outbound links checked: 248
- dead links on the running list: 48
- outbound links OK: 183
- outbound links refused bots (401/403/429, not counted as broken): 15
- cited sources checked: 218299
- banned citations: 1
- app status line: "Live data · checked 6:29 AM"

_Live site: https://knowus.sites.tab.bot/ · generated by `.github/workflows/site-audit.yml`_
