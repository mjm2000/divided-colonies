#!/usr/bin/env python3
"""compat_ee.py DIVCOL OUT : "Divided Colonies: Europa Expanded Compatibility".
Files both mods change are merged three ways with vanilla's as the base. Where they change the same lines:
Europa Expanded wins (with our later-start guard kept), but New World nations and cultures are ours."""
import os, re, subprocess, sys, tempfile, shutil
H = os.path.expanduser
V = H("~/.local/share/Steam/steamapps/common/Europa Universalis IV"); E = H("~/.local/share/Steam/steamapps/workshop/content/236850/2164202838")
D, O = map(os.path.abspath, sys.argv[1:3]); T = tempfile.mkdtemp()
OURS = ("events/RandomEvents.txt", "decisions/")
rd = lambda p: open(p, encoding="latin-1", newline="").read().replace("\r\n", "\n") if os.path.exists(p) else ""
norm = lambda t: re.sub(r"[ \t]+$", "", t, flags=re.M).rstrip("\n") + "\n"
def wr(rel, t):
    p = os.path.join(T, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="latin-1", newline="").write(t)
def files(r):
    return {os.path.relpath(os.path.join(d, f), r) for d, _, fs in os.walk(r) if "/.git" not in d for f in fs}
def code(t): return re.sub(r"#[^\n]*", "", t)
def once(t, a, b, n=1):
    assert t.count(a) >= 1 if n is None else t.count(a) == n, (t.count(a), a); return t.replace(a, b)
def settle(rel, m):
    a, b, c = m.groups()
    if rel.startswith(OURS): return a
    guard = [l + "\n" for l in a.split("\n") if "lsd_start" in l]
    if guard and not code(c).strip().startswith(("country_event", "add_")) and (code(c).strip() or code(b).strip() == "is_year = 1550"): return "".join(guard) + c
    return c
# Vanilla's 12 colonial regions, which Europa Expanded asks for everywhere, are 73 smaller ones in Divided Colonies: ask for the same land as a province group
vreg = {m[1]: re.search(r"provinces = \{([\d\s]*)\}", m[2])[1].split() for m in re.finditer(r"^(colonial_(?!placeholder)\w+) = \{(.*?)^\}", code(rd(V + "/common/colonial_regions/00_colonial_regions.txt")), re.S | re.M)}
assert len(vreg) == 12; groups = rd(D + "/map/provincegroup.txt")
grp = {r: r if re.search(rf"^{r} = ", groups, re.M) else "vanilla_" + r for r in vreg}; X = "(" + "|".join(sorted(vreg, key=len, reverse=True)) + r")\b"
def land(t, ours=""):
    seen = {l.strip() for l in ours.split("\n")}; o = []
    for l in t.split("\n"):
        if "colonial_region = " in l or "colonial_" in l:
            if not (l.strip() in seen and "colonial_region = " in l):
                l = re.sub(r"\bcolonial_region = " + X, lambda m: "province_group = " + grp[m[1]], l)
                l = re.sub(r"(?<!\w)region = " + X, lambda m: "region = " + grp[m[1]], l)
                l = re.sub(r"(?<![\w=] )(?<!\w)" + X + r"(?=\s*= ?\{)", lambda m: grp[m[1]], l)
                l = l.replace("colonial_region = $region$", "province_group = $region$")
        o.append(l)
    return "\n".join(o)
conflicts = 0; both = sorted(f for f in files(E) & files(D) if f.endswith(".txt"))
for f in both:
    v, e, d = (norm(rd(os.path.join(r, f))) for r in (V, E, D))
    if not v.strip(): wr(f, d); continue
    if "# Empty on purpose" in d: wr(f, rd(os.path.join(D, f))); continue # formables of the game that we took out stay out
    p = [os.path.join(T, x) for x in ("_d", "_v", "_e")]
    for q, t in zip(p, (d, v, e)): open(q, "w", encoding="latin-1", newline="").write(t)
    t = subprocess.run(["git", "merge-file", "-p", "-q", "--diff3", "-L", "dc", "-L", "v", "-L", "ee", *p], capture_output=True).stdout.decode("latin-1")
    t, n = re.subn(r"<<<<<<< dc\n(.*?)\|\|\|\|\|\|\| v\n(.*?)=======\n(.*?)>>>>>>> ee\n", lambda m: settle(f, m), t, flags=re.S); conflicts += n
    if f == "decisions/USANation.txt":
        t = once(t, "\t\t\tchange_primary_culture = american\n", "\t\t\tset_country_flag = usa_formed\n\t\t\tcountry_event = { id = ME_USA_Events.1 }\n\t\t\tadd_country_modifier = { name = \"america_weak_currency_modifier\" duration = -1 }\n\t\t\tchange_primary_culture = american\n")
    if f == "history/countries/HOL - Holland.txt":
        t = once(t, "set_legacy_government = administrative_republic }", "government = republic add_government_reform = oligarchy_reform }")
    wr(f, land(t, rd(os.path.join(D, f))))
for q in p: os.remove(q)
# one Gran Colombia: ours (GCL), with their missions and ideas; their decision would make a second one
both_gc = lambda t: re.sub(r"\btag = GRC\b", "OR = { tag = GRC tag = GCL }", t)
for f in ("missions/ME_Colombia_Venezuela_Gran_Colombia_Missions.txt", "common/ideas/000_ME_ideas.txt"): wr(f, land(both_gc(rd(os.path.join(E, f)))))
f = "decisions/ME_Gran_Colombia_Decisions.txt"; wr(f, once(rd(os.path.join(E, f)), "\t\tpotential = {\n", "\t\tpotential = {\n\t\t\talways = no # Divided Colonies has its own\n"))
# where they have a mission tree for a nation of the New World, ours stays away
tags = {"GCL"}
for f in sorted(files(E)):
    if re.match(r"missions/(USA_|ME_(USA|Australia|Brazil|Canada|Colombia|Mexico|Texas)_)", f):
        tags |= set(re.findall(r"\btag = ([A-Z]{3})\b", "".join(re.findall(r"\n\tpotential = \{.*?\n\t\}", code(rd(os.path.join(E, f))), re.S))))
tags -= {"GRC"}; n = 0
for f in sorted(files(D)):
    if not re.match(r"missions/dc_missions_", f): continue
    t = rd(os.path.join(D, f)); used = {x for x in tags if re.search(rf"\btag = {x}\b", t)}
    if used: wr(f, re.sub(r"\n\tpotential = \{\n", "\n\tpotential = {\n\t\tNOT = { OR = { " + " ".join(f"tag = {x}" for x in sorted(used)) + " } } # Europa Expanded has their missions\n", t)); n += 1; print(f, sorted(used))
# Korea: this mission sat on top of another one (slot 1, row 9), above the two it needs (row 13)
f = "missions/ME_Korea_Missions.txt"; t = rd(os.path.join(E, f)); i = t.index("\tKOR_pacify_the_mongols = {"); j = t.index("position = 9", i); assert j - i < 300
wr(f, land(t[:j] + "position = 14" + t[j + 12:]))
for f in sorted(files(E)):
    if f.endswith(".txt") and not os.path.exists(os.path.join(T, f)):
        t = rd(os.path.join(E, f)); u = land(t)
        if u != t: wr(f, u)
new = [r for r in vreg if grp[r] != r]
wr("map/provincegroup.txt", groups.rstrip() + "\n\n# vanilla's colonial regions, for Europa Expanded\n" + "".join(f"{grp[r]} = {{ {' '.join(vreg[r])} }}\n" for r in new))
names = {}
for f in files(V + "/localisation"):
    if f.endswith("_l_english.yml"):
        for m in re.finditer(r'^ (colonial_\w+):\d* "([^"]*)"', open(V + "/localisation/" + f, encoding="utf-8-sig").read(), re.M): names[m[1]] = m[2]
os.makedirs(T + "/localisation"); open(T + "/localisation/dc_compat_ee_l_english.yml", "w", encoding="utf-8-sig").write("l_english:\n" + "".join(f' {grp[r]}:0 "{names.get(r, r[9:].replace("_", " ").title())}"\n' for r in new))
extra = os.path.join(os.path.dirname(os.path.abspath(__file__)), "compat_ee")
if os.path.isdir(extra): shutil.copytree(extra, T, dirs_exist_ok=True)
wr("descriptor.mod", 'name="Divided Colonies: Europa Expanded Compatibility"\nversion="1.0"\ntags={\n\t"Compatibility"\n}\ndependencies={\n\t"Divided Colonies"\n\t"Europa Expanded"\n}\nsupported_version="1.37.*"\n')
bad = 0
for f in files(T):
    t = re.sub(r'"[^"\n]*"', "", code(rd(os.path.join(T, f))))
    if "<<<<" in t or "||||" in t: print("CONFLICT LEFT", f); bad = 1
    if t.count("{") != t.count("}"):
        o = [code(re.sub(r'"[^"\n]*"', "", rd(os.path.join(r, f)))) for r in (V, E, D)]
        print("braces", f, t.count("{") - t.count("}"), "in v/ee/dc:", [x.count("{") - x.count("}") for x in o])
os.makedirs(O, exist_ok=True); subprocess.run(["rsync", "-rc", "--delete", T + "/", O + "/"], check=True); shutil.rmtree(T)
print(len(both), "files merged,", conflicts, "conflicts settled,", n, "of our mission files give way for", " ".join(sorted(tags))); sys.exit(bad)
