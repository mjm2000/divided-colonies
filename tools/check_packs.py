#!/usr/bin/env python3
"""check_packs.py MOD SUB...: the packs next to each other and against OLD (a build with every nation from before the split).
Every file of one path belongs to one pack; braces; no slot of the mod left unfilled by name; and with --old DIR every
nation of the old build is released, named, moved to and given its missions in the same effects as before."""
import collections, glob, os, re, sys
args = sys.argv[1:]; old = None
if "--old" in args: i = args.index("--old"); old = args[i + 1]; del args[i:i + 2]
mod, subs = args[0], args[1:]
rd = lambda p: open(p, encoding="utf-8-sig" if p.endswith(".yml") else "cp1252", errors="replace").read()
files = lambda d: {os.path.relpath(os.path.join(r, f), d) for r, _, fs in os.walk(d) for f in fs if ".git" not in r}
bad = 0
def no(*a):
    global bad; bad += 1; print("BAD", *a)
seen = {}
for s in subs:
    for f in files(s) - {"descriptor.mod"}:
        if f in seen: no(f, "in", seen[f], s)
        seen[f] = s
        if os.path.exists(os.path.join(mod, f)):
            if "/dc_pack_" not in f: no(f, "replaces a file of the mod")
            a, b = (set(re.findall(r"^(\w+) = \{", rd(os.path.join(d, f)), re.M)) for d in (mod, s))
            if a != b: no(f, "other names:", sorted(a ^ b)[:5])
        if f.endswith(".txt"):
            t = re.sub(r"#[^\n]*", "", rd(os.path.join(s, f)))
            if t.count("{") != t.count("}"): no(f, "braces")
base = set()
tags, names, keys = {}, collections.Counter(), collections.Counter()
for d in [mod] + subs:
    for f in glob.glob(d + "/common/country_tags/*.txt"):
        for t, c in re.findall(r'^\s*([A-Z0-9]{3})\s*=\s*"([^"]+)"', rd(f), re.M):
            if t in tags: no("tag twice", t)
            tags[t] = d
            if d != mod and not os.path.exists(f"{d}/common/{c}"): no("no country file", t, c)
    for f in glob.glob(d + "/localisation/*_l_english.yml"):
        for k, v in re.findall(r'^ (\w+):\d* "(.*)"$', rd(f), re.M):
            if d == mod: base.add(k)
            else: keys[k] += 1
            if re.fullmatch(r"[A-Z0-9]{3}", k): names[v] += 1
twice = [k for k, n in keys.items() if n > 1 or k in base]
if twice: no("text twice", twice[:9])
print("nations:", {os.path.basename(d): sum(v == d for v in tags.values()) for d in [mod] + subs}, "same name:", [k for k, n in names.items() if n > 1])
for d in subs:      # a trigger with several lines needs an OR around them
    for f in glob.glob(d + "/common/scripted_triggers/dc_pack_*.txt"):
        for n, b in re.findall(r"^(\w+) = \{\n(.*?)^\}", rd(f), re.M | re.S):
            if not re.match(r"\t(OR = \{\n|always = no\n$)", b) or len(re.findall(r"^\t\w", b, re.M)) != 1: no(f, n, "is not one OR")
def effects(ds):
    c = collections.Counter()
    for d in ds:
        for f in glob.glob(d + "/common/scripted_effects/dc_*.txt"):
            for m in re.findall(r'change_tag = \w+|release = \w+|switch_tag = \w+|log = "[^"]*as [A-Z]{3}"', rd(f)): c[m] += 1
        for f in glob.glob(d + "/common/scripted_triggers/dc_*rev*.txt"):
            for m in re.findall(r"dc_rev_court_\w+ dc_conf_fam_\w+ = yes NOT = \{ exists = \w+", rd(f)): c[m] += 1
    return c
def trees(ds):
    """nation -> its columns"""
    out = collections.defaultdict(set); trig = collections.defaultdict(set)
    tag = lambda b: set(re.findall(r"\btag = (\w+)", b))
    for d in ds:
        for f in glob.glob(d + "/common/scripted_triggers/dc_pack_*_missions.txt"):
            for n, b in re.findall(r"^(\w+) = \{\n(.*?)^\}", rd(f), re.M | re.S): trig[n] |= tag(b.split("AND = {")[0])
    for d in ds:
        for f in glob.glob(d + "/missions/dc_missions_*.txt"):
            for n, b in re.findall(r"^(dc_m_\w+) = \{\n.*?potential = \{\n(.*?)\n\t\}", rd(f), re.M | re.S):
                for t in tag(b.split("AND = {")[0]) | set().union(*(trig[x] for x in re.findall(r"dc_mc_\w+", b))): out[t].add(n)
    return out
if old:
    new_only = lambda c: c
    a, b = effects([old]), effects([mod] + subs)
    oldtags = set(re.findall(r"^\s*([A-Z0-9]{3}) = ", "".join(rd(f) for f in glob.glob(old + "/common/country_tags/*.txt")), re.M))
    core = set(tags) - {t for t, d in tags.items() if d != mod}
    lost = [k for k in a if re.search(r"\w{3}$|\w{3}\"$", k) and b[k] < a[k]]
    if lost: no("effects lost", len(lost), lost[:6])
    print(sum(a.values()), "effects that name a nation in the old build,", sum(b.values()), "now")
    ta, tb = trees([old]), trees([mod] + subs)
    diff = [t for t in ta if ta[t] != tb.get(t)]
    if diff: no("missions differ", len(diff), [(t, ta[t] ^ tb.get(t, set())) for t in diff[:4]])
    print(len(ta), "nations with missions before,", len(tb), "now")
    if set(oldtags) - set(tags): no("nations gone", len(oldtags - set(tags)))
print("faults:", bad); sys.exit(bool(bad))
