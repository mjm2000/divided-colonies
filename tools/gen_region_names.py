#!/usr/bin/env python3
"""Text for the names of colonial nations in common/colonial_regions that have none (they were shown as COLONIAL_TASMANIA_Tasmania)."""
import glob, os, re
M = os.environ["DC_MOD"]; G = os.path.expanduser("~/.local/share/Steam/steamapps/common/Europa Universalis IV"); O = M + "/localisation/dc_region_names_l_english.yml"
have = set()
for r in (G, M):
    for f in glob.glob(r + "/localisation/**/*l_english.yml", recursive=True):
        if f != O: have |= set(re.findall(r"^\s+([\w.\-]+):", open(f, encoding="utf-8-sig", errors="replace").read(), re.M))
out = {}
for f in sorted(glob.glob(M + "/common/colonial_regions/*.txt")):
    t = re.sub(r"#[^\n]*", "", open(f, encoding="latin-1").read())
    regs = sorted((x.upper() for x in re.findall(r"^(colonial_\w+) = \{", t, re.M)), key=len, reverse=True)
    for n in re.findall(r'\bname = "?(\w+)"?', t):
        if n.startswith("COLONIAL_") and n not in have:
            p = next((r for r in regs if n.startswith(r + "_")), None) or re.match(r"COLONIAL_[A-Z]+", n)[0]
            s = n[len(p) + 1:].replace("de_l_Ouest", "de l'Ouest").replace("Van_Diemens", "Van Diemen's").replace("Cao", "Cão")
            out[n] = re.sub(r"^Root_Culture_GetName\b", "[Root.Culture.GetName]", s.replace("Root_Culture_GetName_", "[Root.Culture.GetName] ")).replace("_", " ") if "Root" not in s else "[Root.Culture.GetName] " + s.replace("Root_Culture_GetName_", "").replace("_", " ")
open(O, "w", encoding="utf-8-sig").write("l_english:\n" + "".join(f' {k}:0 "{v}"\n' for k, v in sorted(out.items())))
print(len(out), "names of colonial nations given a text")
