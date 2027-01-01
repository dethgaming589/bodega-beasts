#!/bin/sh
# Starts Bodega Beasts on Linux and keeps its saves in a folder with the game's own name.
here=$(dirname "$(readlink -f "$0")")
game="$here/MyProject4/Binaries/Linux/BodegaBeasts-Linux-Shipping"
config="${XDG_CONFIG_HOME:-$HOME/.config}/Epic"
new="$config/BodegaBeasts"
old="$config/MyProject4"

# Versions before 1.6.1 saved under the project's default name. On the first run, copy those
# saves across. The old files are left alone, and a save that is already here is never replaced.
if [ ! -d "$new/Saved/SaveGames" ]; then
  work="$new/Saved/SaveGames.part"
  if rm -rf "$work" && mkdir -p "$work"; then
    copied=yes
    for f in "$old/Saved/SaveGames/"WildsparkPocket*.sav; do
      [ -f "$f" ] || continue
      cp -p "$f" "$work/" || copied=no
    done
    if [ "$copied" = yes ] && mv "$work" "$new/Saved/SaveGames"; then
      s="Saved/Config/Linux/GameUserSettings.ini"
      if [ -f "$old/$s" ] && [ ! -e "$new/$s" ]; then mkdir -p "$new/Saved/Config/Linux" && cp -p "$old/$s" "$new/$s"; fi
    else
      echo "Could not copy your earlier saves from $old/Saved/SaveGames to $new/Saved/SaveGames." >&2
      echo "The game was not started, so nothing is lost. Free some disk space and try again." >&2
      exit 1
    fi
  else
    echo "Could not create the save folder $new" >&2
    exit 1
  fi
fi

[ -x "$game" ] || chmod +x "$game"
exec "$game" MyProject4 "-UserDir=$new/" "$@"
