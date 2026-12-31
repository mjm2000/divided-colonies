#!/usr/bin/env python3
"""Generates Divided Colonies' culture formables.

For every colonial region, one nation per European culture (close relatives
share one, see FAMILIES), and for every province group a "meta" nation like
the USA for each likely colonizer (GROUP_NAMES). Names are in
formable_names.py; flags come from flags/ (fetch_flags.py), else are black.

    python3 gen_formables.py [MOD_DIR] [GAME_DIR]

Every file it writes is listed in generated_files.txt next to this script;
running it again deletes those and writes them anew, and touches nothing
else. Tags are kept stable in formable_tags.txt next to this script.
"""
import functools, glob, itertools, math, os, re, struct, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
# DC_NATIONS=core: the nations of COLONIZERS (Divided Colonies itself); or the name of a pack:
# only the nations of that submod. Any packs can be switched on together: a pack replaces no
# file of the mod but its own dc_pack_* ones, which the mod has empty (see packed() in
# gen_confederations.py). tools/build_all.sh builds the mod and every pack.
COLONIZERS = "en sc fr es pt nl dk no se ru".split()
PACKS = {
    "celtic": "ie wl".split(),
    "iberian": "ct bq".split(),
    "eastern": "pl lt cu fi cz hu ro ua yu gr".split(),
    "german": ["de"],
    "italian": ["it"],
    "eastasian": "zh ja ko".split(),
}
PACK = os.environ.get("DC_NATIONS", "core")
PACK = None if PACK == "core" else PACK
assert PACK is None or PACK in PACKS, PACK
ACTIVE = PACKS[PACK] if PACK else COLONIZERS
_ALL = f"_{PACK}" if PACK else ""
MOD = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("DC_MOD") or os.path.expanduser("~/.local/share/Paradox Interactive/Europa Universalis IV/mod/divided_colonies"))
GAME = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser(
    "~/.local/share/Steam/steamapps/common/Europa Universalis IV")
LANGS = ["english", "french", "german", "spanish"]

# ---------------------------------------------------------------- cultures

# prefix of the adjective, the country its ideas come from, religion, history
# culture (the first of the list) and every culture that may form the nations
def fam(word, prefix, parent, religion, color, cultures, tech="western", gfx="westerngfx"):
    cultures = cultures.split()
    return dict(word=word, prefix=prefix, parent=parent, religion=religion, color=color, culture=cultures[0], cultures=cultures, tech=tech, gfx=gfx)

FAMILIES = {
    "en": fam("English", "Anglo", "ENG", "protestant", (200, 16, 46), "english american cornish anglosaxon"),
    "sc": fam("Scottish", "Scoto", "SCO", "reformed", (0, 94, 184), "scottish highland_scottish"),
    "ie": fam("Irish", "Hiberno", "IRE", "catholic", (22, 155, 98), "irish"),
    "wl": fam("Welsh", "Cambro", "WLS", "protestant", (0, 177, 64), "welsh"),
    "fr": fam("French", "Franco", "FRA", "catholic", (0, 35, 149), "cosmopolitan_french gascon normand aquitaine burgundian occitain wallonian louisianans quebecois anglois breton"),
    "es": fam("Spanish", "Hispano", "CAS", "catholic", (241, 191, 0), "castillian leonese galician andalucian mexican platinean"),
    "ct": fam("Catalan", "Catalano", "ARA", "catholic", (252, 221, 9), "catalan aragonese"),
    "bq": fam("Basque", "Vasco", "NAV", "catholic", (213, 43, 30), "basque"),
    "pt": fam("Portuguese", "Luso", "POR", "catholic", (0, 102, 0), "portugese brazilian"),
    "nl": fam("Dutch", "Neerlando", "NED", "reformed", (255, 120, 0), "dutch flemish frisian"),
    "de": fam("German", "Germano", "HAB", "protestant", (70, 70, 70), "saxon pommeranian prussian baltic_german lower_saxon hannoverian hessian franconian swabian swiss bavarian austrian gothic_ger"),
    "se": fam("Swedish", "Sueco", "SWE", "protestant", (0, 106, 167), "swedish"),
    "dk": fam("Danish", "Dano", "DAN", "protestant", (198, 12, 48), "danish scanian"),
    "no": fam("Norwegian", "Norwego", "NOR", "protestant", (0, 32, 91), "norwegian icelandic norse"),
    "fi": fam("Finnish", "Finno", "FIN", "protestant", (150, 190, 230), "finnish sapmi karelian ingrian"),
    "it": fam("Italian", "Italo", "TUS", "catholic", (0, 146, 70), "tuscan lombard sardinian romagnan ligurian venetian dalmatian neapolitan piedmontese umbrian sicilian maltese roman etrurian"),
    "cu": fam("Latvian", "Curono", "KUR", "protestant", (158, 48, 57), "latvian estonian livonian"),
    "lt": fam("Lithuanian", "Lithuano", "LIT", "catholic", (253, 185, 19), "lithuanian pruthenian"),
    "pl": fam("Polish", "Polono", "POL", "catholic", (220, 20, 60), "polish schlesian polish_new schlesian_new"),
    "cz": fam("Czech", "Bohemo", "BOH", "protestant", (17, 69, 126), "czech slovak sorbian czech_new slovak_new sorbian_new"),
    "hu": fam("Hungarian", "Hungaro", "HUN", "catholic", (67, 111, 77), "hungarian"),
    "ro": fam("Romanian", "Romano", "WAL", "orthodox", (252, 209, 22), "romanian transylvanian"),
    "ru": fam("Russian", "Russo", "RUS", "orthodox", (0, 57, 166), "russian novgorodian ryazanian russian_new novgorodian_new ryazanian_new"),
    "ua": fam("Ruthenian", "Rutheno", "LIT", "orthodox", (0, 91, 187), "ruthenian byelorussian ruthenian_new byelorussian_new"),
    "yu": fam("South Slavic", "Illyro", "SER", "catholic", (198, 54, 60), "croatian serbian slovene bosnian bulgarian albanian croatian_new serbian_new slovene_new bosnian_new bulgarian_new"),
    "gr": fam("Greek", "Greco", "BYZ", "orthodox", (13, 94, 175), "greek pontic_greek cappadocian_greek goths griko spartan athenian"),
    "zh": fam("Chinese", "Sino", "MNG", "confucianism", (190, 30, 45), "jianghuai chihan cantonese jin wu chimin hakka gan xiang sichuanese xibei hubei zhongyuan shandong_culture", "chinese", "asiangfx"),
    "ja": fam("Japanese", "Nippo", "JAP", "shinto", (212, 145, 200), "togoku japanese kyushuan", "chinese", "asiangfx"),
    "ko": fam("Korean", "Koreo", "KOR", "confucianism", (100, 160, 210), "korean korean_new", "chinese", "asiangfx"),
}
assert sorted(COLONIZERS + sum(PACKS.values(), [])) == sorted(FAMILIES)
WESTERN = {"ENG", "SCO", "IRE", "WLS", "FRA", "CAS", "ARA", "NAV", "POR", "NED", "HAB", "SWE", "DAN", "NOR", "TUS", "MNG", "JAP", "KOR"}      # start with their own units

# ---------------------------------------------------------------- names

sys.path.insert(0, HERE)
from formable_names import ORDER, ADJECTIVES, NAMES, GROUP_ORDER, GROUP_ADJECTIVES, GROUP_NAMES, GROUP_OWN, NEW_CULTURES, NORTH_OF_MEXICO, SPECIALS

# what the stock EU4 font has no letter for
PLAIN = str.maketrans("\u0141\u0142\u0110\u0111\u0218\u0219\u021a\u021b\u0150\u0151\u0170\u0171\u0174\u0175", "LlDdSsTt\u00d6\u00f6\u00dc\u00fcWw")
def plain(name):
    name = name.lstrip("*+=").translate(PLAIN)
    def one(c):
        try:
            c.encode("cp1252")
            return c
        except UnicodeEncodeError:
            return "".join(x for x in unicodedata.normalize("NFD", c) if not unicodedata.combining(x))
    return "".join(map(one, name))

def cells(text):
    return [c for row in text.strip().split("\n") for c in row.split("|")]

REGIONS = " ".join(ORDER).split()

# key, name, family, culture its names come from, where (regions, groups, "*")
def areas_of(text):
    return text.replace("@north", NORTH_OF_MEXICO).split()

CULTURES = [dict(zip(("key", "name", "families", "base", "where"), l.split("|"))) for l in NEW_CULTURES.strip().split("\n")]
for c in CULTURES:
    c["where"], c["families"] = areas_of(c["where"]), c["families"].split()
    # a culture belongs to the first family (they must not overlap)
    if c["key"] not in FAMILIES[c["families"][0]]["cultures"]:
        FAMILIES[c["families"][0]]["cultures"].append(c["key"])

def new_culture(family, key, region_groups):
    """The New World culture a nation of this family takes in a region or group"""
    key = key.removeprefix("colonial_")
    rows = [c for c in CULTURES if family in c["families"]]
    for test in (lambda c: key in c["where"],
                 lambda c: any(g in c["where"] for g in region_groups.get(key, ())),
                 lambda c: "*" in c["where"]):
        for c in rows:
            if test(c):
                return c["key"]

def becomes(family, key, region_groups):
    """The effect that changes the culture: Anglois always become Plantagenian"""
    to = new_culture(family, key, region_groups)
    s = next((s for s in SPECIALS if s["family"] == family and s.get("converts")), None)
    if not s:
        return f"\t\t\tchange_primary_culture = {to}\n"
    return (f"\t\t\tif = {{\n\t\t\t\tlimit = {{ OR = {{ primary_culture = {s['converts']} primary_culture = {s['culture']} }} }}\n"
            f"\t\t\t\tchange_primary_culture = {s['culture']}\n\t\t\t}}\n"
            f"\t\t\telse = {{\n\t\t\t\tchange_primary_culture = {to}\n\t\t\t}}\n")

# ---------------------------------------------------------------- province cultures

def culture_rules(regions, region_groups):
    """Scripted triggers and effects that give a province (or a country's
    primary culture) the New World culture of its region: Spanish settlers in
    Texas become Tejano, elsewhere north of Mexico Chicano, and so on.
    A culture's family: its own for European cultures, the first listed for
    New World ones. A New World culture is right in a region if any of its
    families takes it there (Chicano is right for Catalans in Texas)."""
    nw = {c["key"]: c for c in CULTURES}
    fam_of = {}
    for fam, f in FAMILIES.items():
        for c in f["cultures"]:
            fam_of.setdefault(c, nw[c]["families"][0] if c in nw else fam)
    special = {s["converts"]: s["culture"] for s in SPECIALS if s.get("converts")}
    keep = set(special.values())                     # Plantagenian: right everywhere
    target = lambda fam, r: new_culture(fam, r, region_groups)
    rules = {}                                        # region -> [(culture, to)]
    for r in sorted(regions):
        out = []
        for c, fam in sorted(fam_of.items()):
            if c in keep:
                continue
            if c in special:
                out.append((c, special[c])); continue
            if c in nw and any(target(f, r) == c for f in nw[c]["families"]):
                continue
            to = target(fam, r)
            if to and to != c:
                out.append((c, to))
        rules[r] = out
    t = ["# generated by tools/gen_formables.py: don't edit, run it again", "",
         "# province: in a colonial region, with a culture that should become its",
         "# region's New World culture", "dc_wrong_new_world_culture = {", "\tOR = {"]
    for r, out in rules.items():
        if out:
            t.append(f"\t\tAND = {{ colonial_region = {r} OR = {{ " + " ".join(f"culture = {c}" for c, _ in out) + " } }")
    t += ["\t}", "}", "", "# province: in any of this mod's colonial regions", "dc_in_colonial_region = {", "\tOR = {"]
    t += [f"\t\tcolonial_region = {r}" for r in rules] + ["\t}", "}", ""]
    def effect(name, scope_test, change, what):
        e = [f"# {what}", f"{name} = {{"]
        for r, out in rules.items():
            if not out:
                continue
            by = {}
            for c, to in out:
                by.setdefault(to, []).append(c)
            e.append(f"\tif = {{\n\t\tlimit = {{ {scope_test(r)} }}")
            first = True
            for to, cs in sorted(by.items()):
                cond = " ".join(f"{change[0]} = {c}" for c in cs)
                extra = (f" owner = {{ if = {{ limit = {{ NOT = {{ primary_culture = {to} }} NOT = {{ accepted_culture = {to} }} }}"
                         f" add_accepted_culture = {to} }} }}") if change[1] == "change_culture" else ""
                e.append(f"\t\t{'if' if first else 'else_if'} = {{ limit = {{ OR = {{ {cond} }} }} {change[1]} = {to}{extra} }}")
                first = False
            e.append("\t}")
        e += ["}", ""]
        return e
    s = ["# generated by tools/gen_formables.py: don't edit, run it again", ""]
    s += effect("dc_set_new_world_culture", lambda r: f"colonial_region = {r}", ("culture", "change_culture"),
                "province: take its region's New World culture")
    s += effect("dc_set_new_world_primary_culture", lambda r: f"capital_scope = {{ colonial_region = {r} }}",
                ("primary_culture", "change_primary_culture"), "country: take its capital region's New World culture")
    return "\n".join(t) + "\n", "\n".join(s) + "\n", sum(map(len, rules.values()))

def culture_file(known):
    """common/cultures: the new ones, in their parent's group, with its names"""
    groups = child_blocks(read(os.path.join(GAME, "common/cultures/00_cultures.txt")))
    where = {}
    for group, body in groups.items():
        for culture, inner in child_blocks(body).items():
            where[culture] = (group, inner)
    out = {}
    new = [(c["key"], c["base"]) for c in CULTURES]
    for key, base in new:
        if key in known:
            continue
        group, inner = where[base]
        names = child_blocks(inner)
        body = "".join(f"\t\t{n} = {{{names[n]}}}\n" for n in ("male_names", "female_names", "dynasty_names") if n in names)
        out.setdefault(group, []).append(f"\t{key} = {{\n{body}\t}}\n")
    return "# generated by tools/gen_formables.py: don't edit, run it again\n\n" + \
        "".join(f"{group} = {{\n" + "".join(c) + "}\n\n" for group, c in out.items())
OWN_ADJECTIVE = {"Lusitania": "Lusitanian"}      # not "Luso-Texan"
ADJECTIVE = dict(zip(REGIONS, "|".join(ADJECTIVES).split("|")))

# ---------------------------------------------------------------- reading the mod

def strip_comments(t):
    return re.sub(r"#[^\n]*", "", t)

def child_blocks(text):
    """name = { ... } blocks at the outermost level, however indented"""
    t, out, depth, i = strip_comments(text), {}, 0, 0
    for m in re.finditer(r"([A-Za-z_]\w*)\s*=\s*\{|\{|\}", t):
        if m.start() < i:
            continue
        if m.group(0) == "}":
            depth -= 1
        elif m.group(1) and depth == 0:
            d, j = 1, m.end()
            while d and j < len(t):
                d += {"{": 1, "}": -1}.get(t[j], 0)
                j += 1
            out[m.group(1)] = t[m.end():j - 1]
            i = j
        else:
            depth += 1
    return out

def top_blocks(text):
    t = strip_comments(text)
    out = {}
    for m in re.finditer(r"^([A-Za-z_][\w]*)\s*=\s*\{", t, re.M):
        depth, j = 1, m.end()
        while depth and j < len(t):
            depth += {"{": 1, "}": -1}.get(t[j], 0)
            j += 1
        out[m.group(1)] = t[m.end():j - 1]
    return out

@functools.cache
def read(path):
    # game files are cp1252; a few mod files are UTF-8
    data = open(path, "rb").read()
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace")

def colonial_regions():
    regions = {}
    for f in sorted(glob.glob(os.path.join(MOD, "common/colonial_regions/*.txt"))):
        for name, body in top_blocks(read(f)).items():
            p = re.search(r"provinces\s*=\s*\{([^}]*)\}", body)
            c = re.search(r"color\s*=\s*\{([^}]*)\}", body)
            regions[name] = dict(provinces=[int(x) for x in p.group(1).split()] if p else [],
                                 color=tuple(max(0, min(255, int(float(x)))) for x in c.group(1).split()[:3]) if c else (128, 128, 128))
    return regions

def province_groups():
    # colonial_*: vanilla's colonial regions rebuilt for old missions, not ours; dc_front_*: gen_frontier.py
    return {k: [int(x) for x in v.split()] for k, v in top_blocks(read(os.path.join(MOD, "map/provincegroup.txt"))).items()
            if not k.startswith(("colonial_", "dc_front_"))}

# what the last run wrote, relative to the mod folder
OUTPUT_LIST = os.path.join(HERE, f"generated_files{_ALL}.txt")
def ours():
    # a pack is built in a copy of the mod, so what the mod's own build wrote is ours too
    lists = [l for l in (OUTPUT_LIST, os.path.join(HERE, "generated_files.txt")) if os.path.exists(l)]
    return {os.path.join(MOD, l) for f in lists for l in open(f, encoding="utf-8").read().splitlines() if l}

def known_tags():
    tags = set()
    for f in glob.glob(os.path.join(GAME, "common/country_tags/*.txt")) + glob.glob(os.path.join(MOD, "common/country_tags/*.txt")):
        if f in ours():
            continue
        tags |= set(re.findall(r"^\s*([A-Z0-9]{3})\s*=", read(f), re.M))
    for d in (GAME, MOD):
        for f in glob.glob(os.path.join(d, "decisions/*.txt")) + glob.glob(os.path.join(d, "events/*.txt")):
            if f in ours():
                continue
            tags |= set(re.findall(r"\b(?:change_tag|exists|tag)\s*=\s*([A-Z]{3})\b", read(f)))
    return tags

def parent_block(tag, key):
    tags = "".join(read(f) for f in glob.glob(os.path.join(GAME, "common/country_tags/*.txt")))
    path = re.search(r"^%s\s*=\s*\"([^\"]+)\"" % tag, tags, re.M).group(1)
    return re.search(key + r"\s*=\s*\{[^}]*\}", read(os.path.join(GAME, "common", path))).group(0)

# ---------------------------------------------------------------- tags

TAG_FILE = os.path.join(HERE, "formable_tags.txt")

def assign_tags(keys, taken):
    """keys: [(kind, name, family, title)] -> {key: TAG}; stable between runs"""
    saved = {}
    if os.path.exists(TAG_FILE):
        for line in read(TAG_FILE).splitlines():
            if line.strip() and not line.startswith("#"):
                k, tag = line.split()
                saved[k] = tag
    # file names Windows doesn't allow, and words of the script language
    taken = taken | set("AND NOT ALL ANY ADM DIP MIL REB PIR NAT CON PRN AUX NUL".split())
    for folder in ("common", "decisions", "events", "missions", "history"):
        for f in glob.glob(os.path.join(GAME, folder, "**/*.txt"), recursive=True):
            taken |= {w.upper() for w in re.findall(r"\b([A-Za-z]{3})\s*=", read(f)) if not w.isupper()}
    # keys of other text: the game shows that text instead of our name, or ours in its place
    for root in (GAME, MOD):
        for f in glob.glob(os.path.join(root, "localisation", "**", "*.yml"), recursive=True):
            if os.path.basename(f).startswith("formables_"):
                continue
            taken |= {k for k, _ in re.findall(r"^\s*([A-Z][A-Z0-9]{2})(_ADJ)?:", read(f), re.M)}
    # tags of mods that are played beside this one (other_mods_tags.py)
    taken |= {l.strip() for l in read(os.path.join(HERE, "other_mods_tags.txt")).splitlines() if l.strip() and l[0] != "#"}
    out, used = {}, set(taken)
    for kind, name, fam, title in keys:
        k = f"{kind}:{name}:{fam}"
        if k in saved and saved[k] not in taken:
            out[k] = saved[k]; used.add(saved[k])
    for kind, name, fam, title in keys:
        k = f"{kind}:{name}:{fam}"
        if k in out:
            continue
        word = re.sub(r"[^A-Z]", "", name.upper().replace("COLONIAL_", "").replace("_TERRITORY", ""))
        own = plain(title).upper()
        own = re.sub(r"[^A-Z]", "", "".join(c for c in unicodedata.normalize("NFD", own) if not unicodedata.combining(c)))
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        pairs = lambda w: (w[i] + w[j] + w[k] for i in range(1) for j in range(i + 1, len(w)) for k in range(j + 1, len(w)))
        candidates = itertools.chain(pairs(own[-8:]) if own.startswith(("NEW", "NOV", "NUE", "NOU", "JAUN", "NUOV", "NAUJ")) else pairs(own), pairs(own), pairs(word),
                                     (a + b + c for a in letters for b in letters for c in letters))
        tag = next(c for c in candidates if c not in used)
        out[k] = tag; used.add(tag)
    assert not (PACK and set(out) - set(saved)), "build the mod first: it gives out the tags"
    with open(os.devnull if PACK else TAG_FILE, "w") as f:      # packs may be built side by side
        f.write("# generated: kind:name:culture TAG. Keep it, so tags stay the same.\n")
        for k, v in sorted(out.items()):
            f.write(f"{k} {v}\n")
    return out

# ---------------------------------------------------------------- flags

# no known flag: plain black, run-length encoded
BLACK = struct.pack("<BBBHHBHHHHBB", 0, 0, 10, 0, 0, 0, 0, 0, 128, 128, 24, 0) + b"\xff\0\0\0" * 128

WRITTEN = []    # every file this run writes, for OUTPUT_LIST

def flag(tag, family, key):
    source = os.path.join(HERE, "flags", f"{family}_{key}.tga")
    found = os.path.exists(source)
    path = os.path.join(MOD, f"gfx/flags/{tag}.tga")
    WRITTEN.append(path)
    with open(path, "wb") as f:
        f.write(open(source, "rb").read() if found else BLACK)
    return found

# ---------------------------------------------------------------- writing

def file_name(name, tag=None):
    """Its name without accents or punctuation"""
    return re.sub(r"[^A-Za-z0-9 ]", "", unicodedata.normalize("NFD", name)).strip() or tag

def write(path, text, bom=False):
    WRITTEN.append(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # localisation is UTF-8 with a BOM; the game reads script files as cp1252
    with open(path, "w", encoding="utf-8-sig" if bom else "cp1252", newline="\n") as f:
        f.write(text)

def claims(trigger):
    return f"""			every_province = {{
				limit = {{
					{trigger}
					NOT = {{ owned_by = ROOT }}
				}}
				add_claim = ROOT
			}}"""

def decision(name, tag, family, trigger, need, capital_trigger, rank, meta, step=False, spread=(), group=None, only=None, change=""):
    cultures = "\n".join(f"\t\t\t\tprimary_culture = {c}" for c in only) if only else f"\t\t\t\tculture_group = {group}" if group else "\n".join(f"\t\t\t\tprimary_culture = {c}" for c in FAMILIES[family]["cultures"])
    # A regional nation can still form the nation of its province group, the
    # USA included: those look at changed_from_colonial_nation.
    done = "changed_from_colonial_nation" if meta else "dc_regional_nation"
    # The game no longer calls a country a former colonial nation once its tag
    # has changed, so the group nations ask for our flag as well. step: only
    # for regional nations (the mod has its own decision for the colonies).
    either = lambda *t: "\t\t\tOR = {\n" + "".join(f"\t\t\t\t{x} = yes\n" for x in t) + ("\t\t\t\thas_country_flag = dc_regional_nation\n" if meta else "") + "\t\t\t}\n"
    from_colony = either("is_former_colonial_nation", "is_colonial_nation")
    freed = either("is_former_colonial_nation") if meta else "\t\t\tis_former_colonial_nation = yes\n"
    if step:
        from_colony, freed = "\t\t\thas_country_flag = dc_regional_nation\n", ""
    # land in three regions (or all, where there are fewer), not just one big one
    wide = ""
    if spread:
        wide = ("\t\t\tcalc_true_if = {\n" + "".join(f"\t\t\t\tany_owned_province = {{ colonial_region = {r} }}\n" for r in spread)
                + f"\t\t\t\tamount = {min(3, len(spread))}\n\t\t\t}}\n")
    not_yet = "" if meta else "\t\t\tNOT = { has_country_flag = dc_regional_nation }\n"
    return f"""	{name} = {{
		major = yes
		potential = {{
			dc_rev_settled = yes
			NOT = {{ has_country_flag = changed_from_colonial_nation }}
{not_yet}{from_colony}			OR = {{
{cultures}
			}}
			NOT = {{ exists = {tag} }}
			any_owned_province = {{ {trigger} }}
			OR = {{
				ai = no
				num_of_cities = 3
			}}
		}}
		allow = {{
			adm_tech = 10
{freed}			is_subject = no
			is_at_war = no
			NOT = {{ exists = {tag} }}
			capital_scope = {{
				{capital_trigger}
				is_core = ROOT
			}}
			num_of_owned_provinces_with = {{
				value = {need}
				{trigger}
			}}
{wide}		}}
		effect = {{
			every_country = {{
				limit = {{
					vassal_of = ROOT
					capital_scope = {{ {trigger} }}
				}}
				ROOT = {{ inherit = PREV }}
			}}
{claims(trigger)}
			add_country_modifier = {{
				name = "centralization_modifier"
				duration = 7300
			}}
			add_prestige = 25
			swap_free_idea_group = yes
			set_country_flag = {done}
{change}			if = {{
				limit = {{
					is_part_of_hre = yes
					is_elector = no
				}}
				every_owned_province = {{
					limit = {{ is_part_of_hre = yes }}
					set_in_empire = no
				}}
			}}
			if = {{
				limit = {{ NOT = {{ government_rank = {rank} }} }}
				set_government_rank = {rank}
			}}
			change_tag = {tag}
			swap_non_generic_missions = yes
		}}
		ai_will_do = {{
			factor = 1
		}}
	}}
"""

def main():
    regions = colonial_regions()
    groups = province_groups()
    # the regions that mostly lie in each group
    parts = {g: [r for r, v in regions.items() if 2 * len(set(v["provinces"]) & set(groups[g])) > len(v["provinces"])] for g in groups}
    if sorted("colonial_" + r for r in REGIONS) != sorted(regions):
        sys.exit(f"names and regions differ: {set(regions) ^ {'colonial_' + r for r in REGIONS}}")
    if sorted(GROUP_ORDER) != sorted(groups):
        sys.exit(f"names and province groups differ: {set(groups) ^ set(GROUP_ORDER)}")
    known = {c for f in (GAME, MOD) for p in glob.glob(os.path.join(f, "common/cultures/*.txt")) if p not in ours() for c in re.findall(r"([a-z_]+)\s*=\s*\{", read(p))}
    cultures_text = culture_file(known)
    vanilla_cultures = set(known)
    if set(new_culture(f, "*", {}) for f in FAMILIES) & {None}:
        sys.exit("a family has no New World culture for \"*\"")
    known |= {c["key"] for c in CULTURES}
    if any(s["culture"] not in known for s in SPECIALS):
        sys.exit("a special nation's culture is not in NEW_CULTURES")
    every = [c for f in FAMILIES.values() for c in f["cultures"]]
    if set(every) - known or len(set(every)) != len(every):
        sys.exit(f"unknown cultures {set(every) - known}, or one that is listed twice")

    nations = []   # (kind, key, family, name, adjective, trigger, provinces, accent)
    for fam in FAMILIES:
        for r, name in zip(REGIONS, cells(NAMES[fam]), strict=True):
            info = regions["colonial_" + r]
            nations.append(("region", "colonial_" + r, fam, plain(name), ADJECTIVE[r], f"colonial_region = colonial_{r}", info["provinces"], info["color"]))
    for fam, names in GROUP_NAMES.items():
        for g, adj, name in zip(GROUP_ORDER, GROUP_ADJECTIVES, names.split("|"), strict=True):
            # the region colour most of the group lies in
            accent = max(regions.values(), key=lambda v: len(set(v["provinces"]) & set(groups[g])))["color"]
            if name != "-":
                nations.append(("group", g, fam, plain(name), adj, f"province_group = {g}", groups[g], accent))

    # the special nations: over province groups and regions
    specials = {}
    for s in SPECIALS:
        areas = areas_of(s["where"])
        tests = [f"province_group = {a}" if a in groups else f"colonial_region = colonial_{a}" for a in areas]
        provinces = sorted({p for a in areas for p in (groups[a] if a in groups else regions["colonial_" + a]["provinces"])})
        spread = [r for a in areas for r in (parts[a] if a in groups else ["colonial_" + a])]
        trigger = tests[0] if len(tests) == 1 else "OR = { " + " ".join(tests) + " }"
        accent = max(regions.values(), key=lambda v: len(set(v["provinces"]) & set(provinces)))["color"]
        specials[s["key"]] = dict(s, spread=spread)
        nations.append(("special", s["key"], s["family"], s["name"], s["adjective"], trigger, provinces, accent))


    # every name must be its own, and nobody else's; so must its file name,
    # which has no accents, and Windows ignores case
    seen, files, clashes = {}, {}, []
    theirs = {os.path.basename(f)[:-4].lower() for f in glob.glob(os.path.join(MOD, "common/countries/*.txt")) if f not in ours()}
    for n in nations:
        if n[3] in seen:
            clashes.append(f"{n[3]}: {seen[n[3]]} and {n[2]} {n[1]}")
        seen[n[3]] = f"{n[2]} {n[1]}"
        f = file_name(n[3]).lower()
        if f in files:
            clashes.append(f"file {f}.txt: {files[f]} and {n[2]} {n[1]}")
        if f in theirs:
            clashes.append(f"file {f}.txt: {n[2]} {n[1]} and the mod's own country")
        files[f] = f"{n[2]} {n[1]}"
    for f in glob.glob(os.path.join(GAME, "localisation/**/*_l_english.yml"), recursive=True) \
            + glob.glob(os.path.join(MOD, "localisation/*_l_english.yml")):
        if f not in ours():
            for tag, other in re.findall(r'^\s*([A-Z][A-Z0-9]{2}):\d*\s*"([^"]*)"', read(f), re.M):
                if other in seen:
                    clashes.append(f"{other}: {seen[other]} and the country {tag}")
    if clashes:
        sys.exit("names used twice:\n" + "\n".join(sorted(set(clashes))))


    region_groups = {}
    for gname, rs in parts.items():
        for r in rs:
            region_groups.setdefault(r.removeprefix("colonial_"), []).append(gname)

    tags = assign_tags([(n[0], n[1], n[2], n[3]) for n in nations], known_tags())

    # the tag list keeps every nation; the mod itself only gets the colonizers'
    active = [f for f in FAMILIES if f in ACTIVE]
    nations = [n for n in nations if n[2] in active]

    # clear earlier output
    for f in ([] if PACK else ours()):      # a pack's folder is a fresh copy of the mod
        if os.path.exists(f):
            os.remove(f)

    country_tags = ["# generated by tools/gen_formables.py: don't edit, run it again"]
    decisions = {fam: [] for fam in active}
    blocks = {f['parent']: (parent_block(f['parent'], 'historical_idea_groups'),
                            # they all start with western units
                            parent_block(f['parent'] if f['parent'] in WESTERN else 'HAB', 'historical_units')) for f in FAMILIES.values()}
    real_flags = 0
    loc = []
    for kind, key, fam, name, adj, trigger, provinces, accent in nations:
        tag = tags[f"{kind}:{key}:{fam}"]
        f = FAMILIES[fam]
        # the mod names them "Acadia.txt" and "ACD - Acadia.txt"
        country_file = file_name(name, tag)
        country_tags.append(f'{tag} = "countries/{country_file}.txt"')
        # map colour: the region's, pulled toward the culture's
        color = tuple(min(255, (2 * accent[i] + f["color"][i]) // 3) for i in range(3))
        write(os.path.join(MOD, f"common/countries/{country_file}.txt"),
              f"# {name}: generated by tools/gen_formables.py\n\n"
              f"graphical_culture = {f['gfx']}\n\ncolonial_parent = {f['parent']}\nrandom_nation_chance = 0\n\n"
              f"color = {{ {color[0]} {color[1]} {color[2]} }}\n\n"
              f"{blocks[f['parent']][0]}\n\n"
              f"{blocks[f['parent']][1]}\n")
        write(os.path.join(MOD, f"history/countries/{tag} - {country_file}.txt"),
              f"government = republic\ntechnology_group = {f['tech']}\nprimary_culture = {specials[key]['culture'] if kind == 'special' else new_culture(fam, key, region_groups)}\n"
              f"religion = {f['religion']}\ncapital = {provinces[0]}\n")
        real_flags += flag(tag, fam, key.removeprefix('colonial_'))

        decision_name = f"dc_{key.removeprefix('colonial_')}_{fam}_nation"
        if kind == "region":
            need = min(5, max(1, math.ceil(len(provinces) / 2)))
            capital_trigger, rank = trigger, 2
        else:
            need = min(15, max(1, math.ceil(len(provinces) / 3)))
            capital_trigger, rank = trigger, 3 if len(provinces) > 20 else 2
        if kind == "special":
            s = specials[key]
            decisions[fam].append(decision(decision_name, tag, fam, trigger, need, capital_trigger, rank, True, spread=s["spread"],
                                           only=s.get("who") or FAMILIES[fam]["cultures"],
                                           change=f"\t\t\tchange_primary_culture = {s['culture']}\n"))
        else:
            decisions[fam].append(decision(decision_name, tag, fam, trigger, need, capital_trigger, rank, kind == "group", spread=parts.get(key, ()),
                                           change=becomes(fam, key, region_groups)))
        adjective = OWN_ADJECTIVE.get(name) or (adj if fam == "en" or kind == "special" else f"{f['prefix']}-{adj}")
        where = "colony" if kind == "region" else "united colonies"
        loc += [f' {tag}: "{name}"', f' {tag}_ADJ: "{adjective}"',
                f' {decision_name}_title: "Form {name}"',
                f' {decision_name}_desc: "Our {where} {"has" if kind == "region" else "have"} grown beyond the reach of its {specials[key]["masters"] if kind == "special" else f["word"]} masters. '
                f'United under one government as {name}, we will claim the lands around us as our own."']

    # the mod's own group nations, for a colony that became a regional nation
    for fam, own in GROUP_OWN.items():
        for g, tag in own.items() if fam in active else ():
            size = len(groups[g])
            name = f"dc_{g}_{fam}_step_nation"
            title = re.search(rf'^\s*{tag}:\d*\s*"([^"]*)"', "".join(read(f) for d in (MOD, GAME) for f in sorted(glob.glob(os.path.join(d, "localisation/**/*_l_english.yml"), recursive=True))), re.M).group(1)
            decisions[fam].append(decision(name, tag, fam, f"province_group = {g}", min(15, math.ceil(size / 3)), f"province_group = {g}", 3 if size > 20 else 2, True, True, parts[g], {'en': 'british', 'es': 'iberian'}[fam],
                                           change=becomes(fam, g, region_groups)))
            loc += [f' {name}_title: "Form {title}"', f' {name}_desc: "Alone we are one nation among many. United as {title}, we will claim the lands around us as our own."']

    if not PACK:      # the cultures are the mod's own, packs or no packs
        write(os.path.join(MOD, "common/cultures/formable_cultures.txt"), cultures_text)
        triggers_text, effects_text, n_rules = culture_rules([r for r in regions], region_groups)
        write(os.path.join(MOD, "common/scripted_triggers/dc_new_world_cultures.txt"), triggers_text)
        write(os.path.join(MOD, "common/scripted_effects/dc_new_world_cultures.txt"), effects_text)
        loc += [f' {c["key"]}: "{c["name"]}"' for c in CULTURES if c["key"] not in vanilla_cultures]
    write(os.path.join(MOD, f"common/country_tags/formable_countries{_ALL}.txt"), "\n".join(country_tags) + "\n")
    for fam in active:
        write(os.path.join(MOD, f"decisions/00_{FAMILIES[fam]['word'].lower().replace(' ', '_')}_formables.txt"),
              "# generated by tools/gen_formables.py: don't edit, run it again\n"
              "country_decisions = {\n\n" + "\n".join(decisions[fam]) + "}\n")
    for lang in LANGS:
        write(os.path.join(MOD, f"localisation/formables{_ALL}_l_{lang}.yml"),
              f"l_{lang}:\n" + "\n".join(loc) + "\n", bom=True)
    with open(OUTPUT_LIST, "w", encoding="utf-8") as f:
        f.write("".join(os.path.relpath(p, MOD) + "\n" for p in WRITTEN))
    print(f"{len(nations)} nations: {sum(n[0] == 'region' for n in nations)} regional, "
          f"{sum(n[0] == 'group' for n in nations)} for province groups, {real_flags} with a real flag")

main()
