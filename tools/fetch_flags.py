#!/usr/bin/env python3
"""Downloads the flags in flag_sources.txt from Wikimedia Commons into flags/
(PNG) and writes flags/credits.txt. Files already there are kept.
A line "!culture region" in flag_sources.txt leaves that flag out."""
import json, os, re, struct, subprocess, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "flags")
os.makedirs(OUT, exist_ok=True)
def get(url):
    for wait in (2, 10, 30, 60):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "flag-fetcher/1.0 (python-urllib)"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503): raise
            time.sleep(int(e.headers.get("retry-after") or wait))
    raise RuntimeError("still refused: " + url)
def to_tga(png):
    """EU4 flags are 128x128, 24 bit, bottom row first (needs ImageMagick)"""
    rgb = subprocess.run(["magick", png, "-background", "white", "-flatten", "-resize", "128x128!", "-depth", "8", "rgb:-"], check=True, capture_output=True).stdout
    assert len(rgb) == 128 * 128 * 3, png
    rows = [rgb[y * 384:(y + 1) * 384] for y in range(127, -1, -1)]
    with open(png[:-4] + ".tga", "wb") as t:
        t.write(struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, 128, 128, 24, 0))
        t.write(b"".join(bytes((r[i + 2], r[i + 1], r[i])) for r in rows for i in range(0, 384, 3)))
def main():
    wanted = {}
    for line in open(os.path.join(HERE, "flag_sources.txt"), encoding="utf-8"):
        if line.strip() and line[0] not in "#!":
            key, *files = [x.strip() for x in line.split("|")]
            wanted[key.replace(" ", "_", 1)] = files
    titles = sorted({f for fs in wanted.values() for f in fs}); info = {}
    for i in range(0, len(titles), 40):
        q = urllib.parse.urlencode(dict(action="query", format="json", redirects=1, prop="imageinfo", iiprop="url|extmetadata", iiurlwidth=500,
            iiextmetadatafilter="LicenseShortName|Artist", titles="|".join("File:" + t for t in titles[i:i + 40])))
        d = json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))["query"]
        pages = {p["title"]: p["imageinfo"][0] for p in d["pages"].values() if "imageinfo" in p}
        to = {x["from"]: x["to"] for k in ("normalized", "redirects") for x in d.get(k, [])}
        for t in titles[i:i + 40]:
            n = "File:" + t
            for _ in range(3): n = to.get(n, n)
            if n in pages: info[t] = (n, pages[n])
        time.sleep(1)
    credits = []
    for key, files in wanted.items():
        f = next((f for f in files if f in info), None)
        if not f: print("not found:", key, files[0]); continue
        title, ii = info[f]; path = os.path.join(OUT, key + ".png"); m = ii.get("extmetadata", {})
        if not os.path.exists(path):
            open(path, "wb").write(get(ii["thumburl"])); time.sleep(0.5)
        to_tga(path)
        text = lambda k: " ".join(re.sub(r"<[^>]+>", " ", m.get(k, {}).get("value", "unknown")).split())[:100]
        credits.append(f"{key}: {title[5:]} | {text('LicenseShortName')} | {text('Artist')} | {ii['descriptionurl']}")
    # keep the credit of a flag that didn't come from Commons (Plantagenia's)
    old = os.path.join(OUT, "credits.txt")
    if os.path.exists(old):
        credits += [l for l in open(old, encoding="utf-8").read().splitlines() if l and l.split(":")[0] not in wanted]
    open(old, "w", encoding="utf-8").write("\n".join(credits) + "\n")
    print(len(credits), "flags")

if __name__ == "__main__":
    main()
