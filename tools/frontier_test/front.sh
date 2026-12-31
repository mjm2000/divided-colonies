#!/usr/bin/env bash
# front.sh SAVE YEAR_END DIR : continue SAVE as observer up to YEAR_END; saves and pictures go to DIR
cd ~/eu4test; . ./path.sh; U="$HOME/.local/share/Paradox Interactive/Europa Universalis IV"; mkdir -p $3; cp "$1" "$U/save games/autosave.eu4"; touch "$U/save games/autosave.eu4"
echo 'log = "EPO date"' > "$U/eps.txt"
if [ -z "$4" ]; then ./gstart.sh && ./gplay.sh click:940,930 wait:75 click:1058,665 wait:60 cmd:observe click:1300,300 click:1720,964 key:KP_Add key:KP_Add key:KP_Add key:KP_Add key:space shot:$3/start || exit 1; fi  # a fourth argument: the game is already running
last= ; old=; n=0
while :; do sleep 55; ./gplay.sh key:space wait:1 "cmd:run eps.txt" || { echo "CRASHED after $now"; cp "$U"/logs/{game,error}.log $3/; exit 1; }
 now=$(grep -a "EPO date" "$U/logs/game.log" | tail -1 | grep -oE "[0-9]{4}\.[0-9]+\.[0-9]+" | tail -1); y=${now%%.*}
 echo "$(date +%H:%M) $now mem $(ps -C eu4 -o rss= | sort -n | tail -1)"; [ "$now" = "$old" ] && n=$((n+1)) || n=0; old=$now; [ $n -ge 3 ] && { ./gplay.sh shot:$3/still; echo "STANDS STILL at $now"; n=0; }
 m=$(echo "$now" | awk -F. "{print \$1*365+\$2*30+\$3}"); [ -n "$om" ] && [ $((m-om)) -lt 60 ] && { ./gplay.sh key:space; echo "pause and play were swapped"; }; om=$m
 [ "$((y/10))" != "$last" ] && { ./gplay.sh shot:$3/$now; cp "$U/save games/autosave.eu4" $3/$y.eu4; nice python3 ext.py $3/$y.eu4 $3/$y.json; last=$((y/10)); }
 [ "$y" -ge $2 ] && break; ./gplay.sh key:space; done
cp "$U"/logs/{game,error}.log $3/; systemctl --user stop eu4test; echo "END $now"
