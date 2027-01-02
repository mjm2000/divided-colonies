#!/usr/bin/env bash
# build_all.sh : regenerate Divided Colonies (nations of the usual colonizers) and its six submods
# (Celtic, Iberian, Eastern European, German, Italian and East Asian Colonizers). Each submod only fills
# files the mod has empty (dc_pack_*), so any of them work together.
# DC_MOD=<folder> DC_SUBS=<folder> builds somewhere else than the game's mod folder.
set -eo pipefail; cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
M="$HOME/.local/share/Paradox Interactive/Europa Universalis IV/mod"; export DC_MOD="${DC_MOD:-$M/divided_colonies}"; B="${DC_SUBS:-$(realpath ..)/build/subs}"
echo "== the mod: $DC_MOD"
for g in gen_formables gen_confederations gen_fates gen_revolutions gen_congress gen_slavery gen_secession gen_army gen_divergences gen_railroad gen_new_england gen_frontier gen_missions gen_region_names gen_first_congress gen_minutemen gen_second_of_may guard_tag_decisions; do DC_NATIONS=core python3 $g.py | tail -1; done
echo "== the submods"; mkdir -p "$B"; bash build_packs.sh "$DC_MOD" "$B"; python3 check_packs.py "$DC_MOD" "$B"/* | tail -1 | tee /dev/stderr | grep -q "faults: 0"
[ -z "$DC_SUBS" ] || exit 0
for d in "$B"/*/; do n=$(basename "$d"); mkdir -p "$M/$n"; [ -z "$(ls -A "$M/$n")" ] || grep -q "Divided Colonies: " "$M/$n/descriptor.mod"
 rsync -rc --delete "$d" "$M/$n/"; { cat "$d/descriptor.mod"; echo "path=\"$M/$n\""; } > "$M/$n.mod"; done
echo "installed: $(ls "$B" | tr '\n' ' ')"
