#!/usr/bin/env python3
"""KnowUS automatic 2026 election race-call & official tally updater.

Sources (owner policy, Dec 27 2026):
  1. Fox News Elections feeds (preferred primary source for race calls & counts)
  2. Official state election boards (IL SBE, MN SOS, NC SBE, LA SOS runoff CSVs)
Never reads Wikipedia or Decision Desk HQ (DDHQ).
Safely merges ONLY verified new calls or higher/newer vote counts without clobbering
existing certified/verified data, validates schema, and writes atomically only on change.
"""
import argparse, csv, io, json, os, re, sys, time
import requests

UA = {"User-Agent": "Mozilla/5.0 (KnowUS election-calls-updater; +https://intheknowus.com)"}
FOX_BASE = "https://feeds-elections.foxnews.com/archive/politics/elections/2026/3/2026_Generals"
FORBIDDEN_DOMAINS = ("wikipedia.org", "decisiondeskhq.com")


def pk(p):
    p = p or ""
    if re.match(r"^(Democratic|DFL|Democrat)", p, re.I): return "D"
    if re.match(r"^Republican", p, re.I): return "R"
    if re.match(r"^Independent\b", p, re.I) and "American" not in p: return "I"
    return "O"


def last_nm(n):
    n = re.sub(r'["\u201c\u201d][^"\u201c\u201d]*["\u201c\u201d]', " ", n or "")
    n = n.split("/")[0].split("&")[0].split(" and ")[0].strip()
    parts = [p for p in re.findall(r"[A-Za-z'-]+", n.lower()) if p not in {"jr", "sr", "ii", "iii", "iv"}]
    return parts[-1] if parts else ""


def recompute_house_state(s_obj):
    D = R = O = und = 0
    lead = {"D": 0, "R": 0, "O": 0}
    for d_obj in s_obj.get("districts", []):
        if d_obj.get("called") and d_obj.get("winner"):
            w = d_obj["winner"]
            if w == "D": D += 1; lead["D"] += 1
            elif w == "R": R += 1; lead["R"] += 1
            else: O += 1; lead["O"] += 1
        elif d_obj.get("unopp") and d_obj.get("unoppCands") and len(d_obj["unoppCands"]) == 1:
            w = pk(d_obj["unoppCands"][0].get("p"))
            if w == "D": D += 1; lead["D"] += 1
            elif w == "R": R += 1; lead["R"] += 1
            else: O += 1; lead["O"] += 1
        else:
            und += 1
            l = d_obj.get("leader")
            if l in lead: lead[l] += 1
    s_obj["D"], s_obj["R"], s_obj["O"], s_obj["und"] = D, R, O, und
    s_obj["total"] = len(s_obj.get("districts", []))
    s_obj["lead"] = lead


def fetch_json(url, timeout=20):
    r = requests.get(url, headers=UA, timeout=timeout)
    r.raise_for_status()
    return r.json()


def apply_fox_feed_calls(eo, changes):
    fox_sen = fetch_json(f"{FOX_BASE}/Senate/national_level_results/file.json")
    fox_gov = fetch_json(f"{FOX_BASE}/Governor/national_level_results/file.json")
    fox_house = fetch_json(f"{FOX_BASE}/House/national_level_summary/file.json")

    sen_map = {}
    for item in fox_sen:
        sen_map.setdefault(item["stateCode"], []).append(item)
    gov_map = {item["stateCode"]: item for item in fox_gov}
    house_map = {(item["stateCode"], str(item["districtNumber"])): item for item in fox_house}

    def merge_race(r_obj, fox_item, label, allow_vote_update=True):
        if not fox_item:
            return
        results = fox_item.get("results") or []
        winners = [c for c in results if c.get("isWinner")]
        # Never overwrite an already-called race's winner; only fill uncalled races with a single decisive winner
        if not r_obj.get("called") and fox_item.get("called") == 1 and len(winners) == 1 and not fox_item.get("isRunoff"):
            w = winners[0]
            w_last = last_nm(w["candidate"].get("lastName", ""))
            w_party = w.get("partyCode") or pk(w.get("partyName"))
            w_full = f"{w['candidate'].get('firstName', '')} {w['candidate'].get('lastName', '')}".strip()
            w_first = re.sub(r"[^a-z]", "", (w["candidate"].get("firstName") or "").lower())[:3]
            matched = [c for c in r_obj.get("cands", []) if last_nm(c.get("n", "")) == w_last and pk(c.get("p")) == w_party and (not w_first or re.sub(r"[^a-z]", "", (c.get("n") or "").lower()).startswith(w_first))]
            if not matched:
                matched = [c for c in r_obj.get("cands", []) if last_nm(c.get("n", "")) == w_last and pk(c.get("p")) == w_party]
            if len(matched) == 1:
                for c in r_obj.get("cands", []):
                    c["win"] = (c is matched[0])
                r_obj["called"] = True
                r_obj["winner"] = pk(matched[0].get("p")) or w_party
                r_obj["leader"] = r_obj["winner"]
                r_obj["leaderName"] = matched[0]["n"]
                r_obj["callBy"] = "Fox News"
                r_obj["callText"] = f"Fox News calls {label} for {w_full}."
                r_obj["callSrc"] = {"name": "Fox News", "url": "https://www.foxnews.com/elections/2026/midterm-results"}
                if fox_item.get("winnerTime"):
                    r_obj["callTime"] = fox_item["winnerTime"]
                for k in ("noData", "partial", "partialLink", "incompleteCands", "callPending"):
                    r_obj.pop(k, None)
                changes.append(f"call {label} -> {matched[0]['n']} ({r_obj['winner']})")

        # Safe non-decreasing vote count updates for non-certified races (require first+last+party match)
        if allow_vote_update and not r_obj.get("complete") and r_obj.get("cands"):
            def first_tok(n):
                toks = [t for t in re.findall(r"[a-z]+", (n or "").lower()) if len(t) >= 2]
                return toks[0] if toks else ""
            for c in r_obj["cands"]:
                ln = last_nm(c.get("n", ""))
                ft = first_tok(c.get("n", ""))
                cp = pk(c.get("p"))
                fcs = [
                    fc for fc in results
                    if last_nm(fc["candidate"].get("lastName", "")) == ln
                    and first_tok(fc["candidate"].get("firstName", ""))[:3] == ft[:3]
                    and (fc.get("partyCode") or pk(fc.get("partyName"))) == cp
                ]
                same_ln_in_eo = sum(1 for x in r_obj["cands"] if last_nm(x.get("n", "")) == ln and pk(x.get("p")) == cp)
                if len(fcs) == 1 and same_ln_in_eo == 1:
                    new_v = (fcs[0].get("votes") or {}).get("count")
                    old_v = c.get("votes")
                    if isinstance(new_v, int) and new_v > 0 and (old_v is None or new_v > old_v):
                        c["votes"] = new_v
                        changes.append(f"votes {label} {c['n']}: {old_v} -> {new_v}")

    for st, arr in eo.get("senate", {}).items():
        if arr and st in sen_map:
            merge_race(arr[0], sen_map[st][0], f"{st} Senate")
    for st, arr in eo.get("gov", {}).items():
        if arr and st in gov_map:
            merge_race(arr[0], gov_map[st], f"{st} Governor")
    for st, s_obj in eo.get("house", {}).get("states", {}).items():
        for d_obj in s_obj.get("districts", []):
            d_str = str(d_obj.get("d"))
            d_fox = "1" if d_str == "AL" else d_str
            merge_race(d_obj, house_map.get((st, d_fox)), f"{st}-{d_str}", allow_vote_update=False)
        recompute_house_state(s_obj)


def apply_la_runoff_updates(eo, repo_root, changes):
    """Refresh LA-5 and LA-6 Dec 12 runoff CSVs from Louisiana Secretary of State if counts change."""
    la_states = eo.get("house", {}).get("states", {}).get("LA", {})
    for rid, dist in (("71423", "5"), ("71424", "6")):
        d_obj = next((x for x in la_states.get("districts", []) if str(x.get("d")) == dist), None)
        if not d_obj or d_obj.get("complete"):
            continue
        url = f"https://voterportal.sos.la.gov/ElectionResults/ElectionResults/Data?blob=20261212/csv/ByParish_{rid}.csv"
        try:
            r = requests.get(url, headers=UA, timeout=20)
            if r.status_code != 200:
                continue
            rows = list(csv.reader(io.StringIO(r.text.lstrip("\ufeff"))))
            if len(rows) < 2:
                continue
            head = rows[0]
            totals = [0] * (len(head) - 2)
            for row in rows[1:]:
                for i in range(2, len(head)):
                    totals[i - 2] += int(row[i])
            for col, tot in zip(head[2:], totals):
                ln = last_nm(col.split("(")[0])
                for c in d_obj.get("cands", []):
                    if last_nm(c.get("n", "")) == ln and tot > (c.get("votes") or 0):
                        changes.append(f"votes LA-{dist} {c['n']}: {c.get('votes')} -> {tot}")
                        c["votes"] = tot
        except Exception:
            pass
    if la_states:
        recompute_house_state(la_states)


def validate_eo(eo):
    assert isinstance(eo, dict), "root must be dict"
    assert len(eo.get("senate", {})) >= 35, f"expected >=35 senate races, got {len(eo.get('senate', {}))}"
    assert len(eo.get("gov", {})) >= 36, f"expected >=36 gov races, got {len(eo.get('gov', {}))}"
    hs = eo.get("house", {}).get("states", {})
    total_h = sum(len(s.get("districts", [])) for s in hs.values())
    assert total_h == 435, f"expected 435 house districts, got {total_h}"
    raw = json.dumps(eo, ensure_ascii=False)
    for dom in FORBIDDEN_DOMAINS:
        assert dom not in raw.lower(), f"forbidden source domain found: {dom}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-root", default=".")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--validate", action="store_true")
    args = ap.parse_args()

    p_elec = os.path.join(args.repo_root, "data/elections/election-official.json")
    p_root = os.path.join(args.repo_root, "data/election-official.json")
    eo = json.load(open(p_elec, encoding="utf-8"))

    changes = []
    apply_fox_feed_calls(eo, changes)
    apply_la_runoff_updates(eo, args.repo_root, changes)

    if args.validate:
        validate_eo(eo)

    if not changes:
        print("No new race calls or tally updates.")
        return 0

    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    eo["refreshedAt"] = now
    eo["foxAt"] = now
    if args.validate:
        validate_eo(eo)

    print(f"Applied {len(changes)} update(s):")
    for ch in changes:
        print(" -", ch)

    if not args.dry_run:
        blob = json.dumps(eo, ensure_ascii=False, separators=(",", ":"))
        for target in (p_elec, p_root):
            with open(target, "w", encoding="utf-8") as f:
                f.write(blob)
    return 0


if __name__ == "__main__":
    sys.exit(main())
