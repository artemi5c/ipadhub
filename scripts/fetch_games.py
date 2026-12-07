"""Writes games.json: upcoming Canadiens (NHL) and Victoire (PWHL) game dates.

Run daily by .github/workflows/games.yml. Uses only the Python standard library.
Each source is best-effort: if one fails, the other still writes its games.
"""
import json
import urllib.request

UA = {"User-Agent": "studio-hub/1.0"}


def get_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def canadiens():
    data = get_json("https://api-web.nhle.com/v1/club-schedule-season/MTL/now")
    return [{"date": g["gameDate"][:10], "team": "habs"} for g in data.get("games", []) if g.get("gameDate")]


def victoire():
    # PWHL schedules come from HockeyTech's public feed (the key is the one embedded in thepwhl.com).
    url = ("https://lscluster.hockeytech.com/feed/index.php?feed=modulekit&view=schedule"
           "&key=446521baf8c38984&client_code=pwhl&fmt=json&lang=en")
    data = get_json(url)
    games = data.get("SiteKit", {}).get("Schedule", []) or []
    out = []
    for g in games:
        text = " ".join(str(v) for v in g.values() if isinstance(v, str))
        if "Montr" not in text:
            continue
        date = g.get("date_played") or g.get("GameDateISO8601", "")[:10]
        if date:
            out.append({"date": date[:10], "team": "victoire"})
    return out


def main():
    games = []
    for name, fn in (("Canadiens", canadiens), ("Victoire", victoire)):
        try:
            found = fn()
            print(f"{name}: {len(found)} games")
            games += found
        except Exception as e:  # keep going if one league's feed changes
            print(f"{name}: skipped ({e})")
    # if both teams play the same day, keep the first one listed (Canadiens)
    seen, unique = set(), []
    for g in sorted(games, key=lambda g: g["date"]):
        if g["date"] not in seen:
            seen.add(g["date"])
            unique.append(g)
    with open("games.json", "w", encoding="utf-8") as f:
        json.dump(unique, f, indent=1)
    print(f"wrote {len(unique)} game days")


if __name__ == "__main__":
    main()
