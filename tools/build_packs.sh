#!/usr/bin/env bash
# build_packs.sh MOD OUT : every submod into OUT/<folder>, from the built mod MOD (nothing in MOD changes)
# A submod is what its build has that the mod lacks. They are built side by side.
set -eo pipefail; M=$(realpath -e "$1"); mkdir -p "$2"; O=$(realpath "$2"); cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d -p "$O" .work.XXXX); trap 'rm -rf "$W"' EXIT
name(){ case $1 in celtic) echo "Celtic Colonizers";; iberian) echo "Iberian Colonizers";; eastern) echo "Eastern European Colonizers";; german) echo "German Colonizers";; italian) echo "Italian Colonizers";; eastasian) echo "East Asian Colonizers";; esac; }
folder(){ case $1 in eastern) echo dc_eastern_european_colonizers;; eastasian) echo dc_east_asian_colonizers;; *) echo "dc_$1_colonizers";; esac; }
one(){ set -eo pipefail; p=$1; rsync -a --exclude=.git "$M/" "$W/$p/"
 for g in gen_formables gen_confederations gen_fates gen_revolutions gen_missions; do DC_NATIONS=$p DC_MOD="$W/$p" python3 $g.py > "$W/$p.$g.log" 2>&1 || { cat "$W/$p.$g.log"; return 1; }; done
 S="$W/sub_$p"; mkdir "$S"; rsync -rc --compare-dest="$M/" "$W/$p/" "$S/"; find "$S" -type d -empty -delete
 printf 'name="Divided Colonies: %s"\nversion="1.0"\ntags={\n\t"New Nations"\n\t"Expansion"\n}\ndependencies={\n\t"Divided Colonies"\n}\nsupported_version="1.37.*"\n' "$(name $p)" > "$S/descriptor.mod"
 d="$O/$(folder $p)"; mkdir -p "$d"; rsync -rc --delete "$S/" "$d/"; echo "$(folder $p): $(cat "$d"/common/country_tags/*.txt | grep -c '= "') nations, $(find "$d" -type f | wc -l) files"; }
pids=(); for p in celtic iberian eastern german italian eastasian; do one $p & pids+=($!); done
for i in "${pids[@]}"; do wait "$i"; done
