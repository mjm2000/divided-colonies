#!/usr/bin/env bash
# merge_parts.sh : build the later start dates and the Great Awakenings, and copy both into Divided Colonies.
# They used to be mods of their own (later_starts, great_awakenings). They are built in ../build first,
# because awakenings/build.py empties its output folder. Files are only added or updated, never deleted:
# files a part no longer has are listed at the end, to be removed by hand.
# awakenings/build.py needs a Python with PIL
set -e; cd "$(dirname "$0")"
MOD="${1:-$HOME/.local/share/Paradox Interactive/Europa Universalis IV/mod/divided_colonies}"
[ -e "$MOD/descriptor.mod" ] || { echo "$MOD is not a mod folder"; exit 1; }
B="$(realpath ..)/build"; mkdir -p "$B/later_starts" "$B/great_awakenings"
python3 later_starts/build.py "$B/later_starts" >/dev/null & a=$!
[ -e "$B/great_awakenings/descriptor.mod" ] || touch "$B/great_awakenings/descriptor.mod"
/etc/profiles/per-user/jimmy/bin/python3 awakenings/build.py --out "$B/great_awakenings" >/dev/null & b=$!
wait $a; wait $b
python3 later_starts/verify.py "$B/later_starts"
for p in later_starts great_awakenings; do (cd "$B/$p" && find . -type f ! -name descriptor.mod | sort); done > "$B/files.new"
[ -e merged_files.txt ] && comm -23 merged_files.txt <(sort -u "$B/files.new") | sed 's/^/no longer built: /'
for p in later_starts great_awakenings; do rsync -rc --exclude=/descriptor.mod "$B/$p/" "$MOD/"; done
sort -u "$B/files.new" > merged_files.txt; echo "$(wc -l < merged_files.txt) files merged into $MOD"
