#!/usr/bin/env bash
# play.sh fresh|cont STEP... : run:FILE  pass:SECONDS  obs  shot:NAME  tag:XXX  cmd:TEXT
# keeps the console closed and the game paused between steps
export DISPLAY=:98; D=~/gatest; L="$HOME/gatest/home/.local/share/Paradox Interactive/Europa Universalis IV/logs/game.log"
click(){ xdotool mousemove $1 $2; sleep .3; xdotool click 1; sleep .5; }
con(){ xdotool key grave; sleep .8; xdotool type --delay 35 "$1"; xdotool key Return; sleep ${2:-2}; xdotool key grave; sleep .6; }
menu(){ import -window root $D/_m.png 2>/dev/null; magick $D/_m.png -crop 180x60+1735+150 +repage $D/_a.png; magick $D/s0.png -crop 180x60+1735+150 +repage $D/_b.png
  r=$(magick compare -metric RMSE $D/_a.png $D/_b.png null: 2>&1 | sed 's/.*(\(.*\))/\1/'); awk "BEGIN{exit !($r<0.05)}"; }
if [ "$1" = fresh ]; then
  systemctl --user stop gatest 2>/dev/null; sleep 3; rm -f "$L"
  systemd-run --user --collect --unit=gatest -p StandardOutput=null $D/launch.sh >/dev/null 2>&1
  for i in $(seq 100); do sleep 4; menu && break; systemctl --user is-active -q gatest >/dev/null || [ $i -lt 5 ] || { echo "EU4 DIED"; exit 1; }; done
  echo "menu after ~$((i*4))s"; sleep 4
  click 867 991; sleep 25; click 679 853; sleep 3; click 1790 1046; sleep 10; click 1055 719; sleep 60; click 960 879; sleep 1; click 960 500; sleep 1
fi
shift
for s in "$@"; do v=${s#*:}; case $s in
 run:*) con "run $v" 3;; cmd:*) con "$v" 2;; obs) con observe 2;; fast) click 1300 300; for k in 1 2 3 4; do xdotool key plus; sleep .3; done;; tag:*) con "tag $v" 3;;
 pass:*) click 1300 300; xdotool key space; sleep $v; xdotool key space; sleep 1;;
 tick:*) n=$(grep -ac "GAX tick" "$L"); click 1300 300; xdotool key space; for q in $(seq $((v*4))); do [ $(grep -ac "GAX tick" "$L") -gt $n ] && break; sleep .25; done; xdotool key space; sleep .6;;
 click:*) xdotool mousemove ${v/,/ }; sleep .3; xdotool click 1; sleep 1.2;;
 key:*) xdotool key "$v"; sleep .4;;
 shot:*) import -window root $D/$v.png;;
esac; systemctl --user is-active -q gatest >/dev/null || { echo "EU4 DIED at $s"; break; }; done
grep -a "GAX" "$L" | sed 's/.*EVENT //' 
