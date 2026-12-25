#!/usr/bin/env bash
D=$HOME/gatest; REAL=$HOME
export DISPLAY=:98 SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy LIBGL_ALWAYS_SOFTWARE=1 __GLX_VENDOR_LIBRARY_NAME=mesa SteamAppId=236850 SteamGameId=236850
unset WAYLAND_DISPLAY XDG_DATA_HOME
export LD_LIBRARY_PATH=/nix/store/lvncqfg3as87225rxnaq34icw7wcj7sy-glu-9.0.3/lib:$LD_LIBRARY_PATH
if ! { [ -f $D/xvfb.pid ] && kill -0 "$(cat $D/xvfb.pid)" 2>/dev/null; }; then
  setsid Xvfb :98 -screen 0 1920x1080x24 +extension GLX >$D/xvfb.log 2>&1 < /dev/null & echo $! > $D/xvfb.pid; sleep 2
fi
# EU4 finds its user folder from the passwd entry, not $HOME: mount the private one over it
P=".local/share/Paradox Interactive/Europa Universalis IV"
BW=$(command -v bwrap || ls -d /nix/store/*bubblewrap*/bin/bwrap | head -1)
cd "$REAL/.local/share/Steam/steamapps/common/Europa Universalis IV" &&
exec "$BW" --dev-bind / / --bind "$D/home/$P" "$REAL/$P" --die-with-parent steam-run ./eu4 "$@" > $D/eu4.out 2>&1
