#!/usr/bin/env python3
"""other_mods_tags.py MODFOLDER... : writes other_mods_tags.txt, the country tags (and three-letter texts) of mods
that Divided Colonies should work beside; gen_formables.py gives none of them to its own nations."""
import glob, os, re, sys
out = set()
for m in sys.argv[1:]:
    for f in glob.glob(m + "/common/country_tags/*.txt"):
        out |= set(re.findall(r"^\s*([A-Z][A-Z0-9]{2})\s*=", open(f, encoding="latin-1").read(), re.M))
    for f in glob.glob(m + "/localisation/**/*.yml", recursive=True):
        out |= {k for k, _ in re.findall(r"^\s*([A-Z][A-Z0-9]{2})(_ADJ)?:", open(f, encoding="utf-8-sig", errors="replace").read(), re.M)}
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "other_mods_tags.txt"), "w").write("# Europa Expanded (2164202838); written by other_mods_tags.py\n" + "\n".join(sorted(out)) + "\n")
print(len(out))
