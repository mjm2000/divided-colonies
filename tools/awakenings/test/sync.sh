#!/usr/bin/env bash
# copy both mods and the console tests to a private EU4 user folder on nms (~/gatest), apart from ~/eu4test
set -e
T=/tmp/claude-1000/s/048013307914/scratchpad/gabuild; mkdir -p "$T"; /etc/profiles/per-user/jimmy/bin/python3 "$(dirname "$0")/../build.py" --log ${YEARS:+--years $YEARS} --out "$T/great_awakenings"
L="$HOME/.local/share/Paradox Interactive/Europa Universalis IV/mod"; R="gatest/home/.local/share/Paradox Interactive/Europa Universalis IV"
ssh nms "mkdir -p '$R/mod'; mkdir -p gatest/home/.steam; ln -sfn ~/.steam/sdk64 gatest/home/.steam/sdk64"
rsync -a --delete --exclude .git "$L/divided_colonies" "$T/great_awakenings" "nms:$R/mod/"
python3 "$(dirname "$0")/gen_tests.py"; (cd "$(dirname "$0")" && python3 gen_sim.py)
rsync -a "$(dirname "$0")"/ga*.txt "nms:$R/" 2>/dev/null || true
rsync -a "$(dirname "$0")"/{launch,play}.sh nms:gatest/
ssh nms "cd '$R' && for f in settings.txt pdx_settings.txt gameplaysettings.txt messagetypes_custom.txt; do [ -e \$f ] || cp \"\$HOME/.local/share/Paradox Interactive/Europa Universalis IV/\$f\" . ; done
 sed 's/^path=.*//; s/^archive=.*//' mod/divided_colonies/descriptor.mod > mod/div.mod; echo \"path=\\\"\$HOME/.local/share/Paradox Interactive/Europa Universalis IV/mod/divided_colonies\\\"\" >> mod/div.mod
 cp mod/great_awakenings/descriptor.mod mod/ga.mod; echo \"path=\\\"\$HOME/.local/share/Paradox Interactive/Europa Universalis IV/mod/great_awakenings\\\"\" >> mod/ga.mod
 echo '{\"enabled_mods\":[\"mod/div.mod\",\"mod/ga.mod\"],\"disabled_dlcs\":[]}' > dlc_load.json"
