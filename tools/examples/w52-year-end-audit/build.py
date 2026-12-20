import json, copy, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories import *
def clean(b):
    b = copy.deepcopy(b)
    for k in ("say", "tt_say", "tt_end", "yt_say", "yt_end"): b.pop(k, None)
    return b
def tt_art(lst):
    for a in lst: a["x"] = round(min(a.get("x", 0.5), 0.62) * 0.94, 3); a["s"] = round(a["s"] * 0.9, 3)
def cut(st, which):
    hook = st[which]; beats = [hook] + st["body"]
    r = dict(date=st["date"], slug=f"{WK}-{st['n']}-{st['slug']}-{which.lower()}", beats=[])
    tiktok = which == "C"; yt = which == "D"
    r["cover"] = {k: copy.deepcopy(v) for k, v in hook.items() if k in ("bg", "head", "hl", "hsize", "art", "sub")}
    for b in beats:
        nb = clean(b)
        if tiktok:
            nb["series"] = f"{SERIES} · DAY {st['n']}"; tt_art(nb.get("art", []))
            if b.get("end"): nb["end"] = b["tt_end"]
        if yt and b.get("end"): nb["end"] = b["yt_end"]
        r["beats"].append(nb)
    if tiktok: r["cover"]["series"] = f"{SERIES} · DAY {st['n']}"; tt_art(r["cover"]["art"])
    return r

if __name__ == "__main__":
    S.sort(key=lambda x: x["n"])
    out = os.path.join(D, "out"); os.makedirs(out, exist_ok=True)
    for w, nm in (("A", "reels"), ("B", "trials"), ("C", "tiktoks"), ("D", "shorts")):
        json.dump([cut(s, w) for s in S if not (w == "D" and SLOTS[s["date"]][5] is None)], open(f"{out}/{nm}.json", "w"), indent=1, ensure_ascii=False)
    lines = []
    for s in S:
        base = s["n"] * 100
        lines += [dict(id=base + o, chapter=f"day{s['n']}-hook-{k.lower()}", text=s[k]["say"]) for k, o in (("A", 10), ("B", 20), ("C", 30), ("D", 35))]
        for i, b in enumerate(s["body"][:-1]): lines.append(dict(id=base + 40 + i * 6, chapter=f"day{s['n']}-body", text=b["say"]))
        e = s["body"][-1]
        lines += [dict(id=base + 90, chapter=f"day{s['n']}-end-ig", text=e["say"]), dict(id=base + 95, chapter=f"day{s['n']}-end-tt", text=e["tt_say"]), dict(id=base + 97, chapter=f"day{s['n']}-end-yt", text=e["yt_say"])]
    json.dump(lines, open(f"{out}/thecostnerd-{WK}-lines.json", "w"), indent=1, ensure_ascii=False)
    meta = [dict(n=s["n"], date=s["date"], slug=s["slug"], file=s["file"], ph=s.get("ph", False), hooks=s["hooks"], ig=s["ig"], tt=s["tt"], yt=s["yt"], slot=SLOTS[s["date"]],
                 script=[s["A"]["say"]] + [b["say"] for b in s["body"]], heads=[s["A"]["head"]] + [b.get("head", b.get("end", "")) for b in s["body"]]) for s in S]
    json.dump(meta, open(f"{out}/meta.json", "w"), indent=1, ensure_ascii=False)
    for s in S:
        w = len(re.findall(r"[A-Za-z'-]+", " ".join([s["A"]["say"]] + [b["say"] for b in s["body"]])))
        print(s["n"], s["slug"], w, "words | IG", len(s["ig"]), "| TT", len(s["tt"]), "| YT", [len(t) for t in s["yt"]], "| hooks", [len(h[1].split()) for h in s["hooks"]])
    print(len(lines), "Kokoro lines")
