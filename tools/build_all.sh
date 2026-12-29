#!/usr/bin/env bash
# build_all.sh : regenerate Divided Colonies (nations of the usual colonizers) and its submod
# "Uncommon Colonizers" (nations of every other European culture).
# The submod is what a build with every nation has that differs from the mod itself, so
# with it switched on the game is the same as one mod with all of them.
set -eo pipefail; cd "$(dirname "$0")"
M="$HOME/.local/share/Paradox Interactive/Europa Universalis IV/mod"; G="$M/divided_colonies"; S="$M/dc_uncommon_colonizers"; A="$(realpath ..)/build/all_nations"
gen(){ for g in gen_formables gen_confederations gen_revolutions gen_congress gen_slavery gen_secession gen_army gen_divergences gen_railroad gen_frontier gen_missions; do python3 $g.py | tail -1; done; }
echo "== the mod"; DC_NATIONS=core gen; python3 guard_tag_decisions.py | tail -1
echo "== with every nation"; mkdir -p "$A"; rsync -a --delete "$G/" "$A/"; DC_NATIONS=all DC_MOD="$A" gen
# a file the mod has and the full build lacks could not be taken away by a submod
gone=$(cd "$G" && find . -type f | while read -r f; do [ -e "$A/$f" ] || echo "$f"; done); [ -z "$gone" ] || { echo "only in the mod: $gone"; exit 1; }
T="$(realpath ..)/build/submod"; rm -rf "$T"; mkdir -p "$T"
rsync -rc --compare-dest="$G/" "$A/" "$T/"; find "$T" -type d -empty -delete
cat > "$T/descriptor.mod" <<'X'
name="Divided Colonies: Uncommon Colonizers"
version="1.0"
tags={
	"New Nations"
	"Expansion"
}
dependencies={
	"Divided Colonies"
}
supported_version="1.37.*"
X
mkdir -p "$S"; [ -z "$(ls -A "$S")" ] || grep -q "Uncommon Colonizers" "$S/descriptor.mod"
rsync -rc --delete "$T/" "$S/"; { cat "$S/descriptor.mod"; echo "path=\"$S\""; } > "$M/dc_uncommon_colonizers.mod"
echo "submod: $(find "$S" -type f | wc -l) files"
