#!/usr/bin/env bash
# Installs Bodega Beasts on Linux.
#   bash install.sh                 download the newest release and install it
#   bash install.sh FILE.tar.gz     install from a file you already have
#   bash install.sh --uninstall     remove the game (your save is kept)
set -euo pipefail

main() {
  local repo="dethgaming589/bodega-beasts" file="BodegaBeasts-Linux.tar.gz"
  local data="${XDG_DATA_HOME:-$HOME/.local/share}"
  local dir="$data/BodegaBeasts" cmd="$HOME/.local/bin/bodega-beasts" menu="$data/applications/bodega-beasts.desktop"

  if [ "${1:-}" = "--uninstall" ]; then
    rm -rf -- "$dir"; rm -f -- "$cmd" "$menu"
    echo "Bodega Beasts was removed. Your save was kept."
    return
  fi

  [ "$(uname -s)-$(uname -m)" = "Linux-x86_64" ] || { echo "This version needs 64-bit Linux on an Intel or AMD computer." >&2; return 1; }
  mkdir -p "$data" "$(dirname "$cmd")" "$(dirname "$menu")"
  # Work next to the final folder, so an interrupted install never breaks an existing one.
  tmp="$(mktemp -d "$data/.bodega-beasts.XXXXXX")"
  trap 'rm -rf -- "$tmp"' EXIT

  local pack="${1:-}"
  if [ -z "$pack" ]; then
    pack="$tmp/$file"
    echo "Downloading Bodega Beasts (about 383 MB)..."
    if ! curl -fL --progress-bar -o "$pack" "https://github.com/$repo/releases/latest/download/$file" 2>"$tmp/curl.log"; then
      # A private repo needs the GitHub command, signed in to an account that can see it.
      if command -v gh >/dev/null && gh auth status >/dev/null 2>&1; then
        gh release download -R "$repo" -p "$file" -O "$pack" --clobber
      else
        echo "Could not download the game. If the repo is private, install the GitHub CLI and run: gh auth login" >&2
        return 1
      fi
    fi
  fi
  [ -f "$pack" ] || { echo "File not found: $pack" >&2; return 1; }

  echo "Extracting..."
  mkdir "$tmp/new"
  tar -xzf "$pack" -C "$tmp/new"
  [ -f "$tmp/new/BodegaBeasts/BodegaBeasts.sh" ] || { echo "That file is not a Bodega Beasts download." >&2; return 1; }
  chmod +x "$tmp/new/BodegaBeasts/BodegaBeasts.sh"
  if [ -e "$dir" ]; then mv -- "$dir" "$tmp/old"; fi
  mv -- "$tmp/new/BodegaBeasts" "$dir"

  printf '#!/bin/sh\nexec "%s/BodegaBeasts.sh" "$@"\n' "$dir" > "$cmd"
  chmod +x "$cmd"
  printf '[Desktop Entry]\nType=Application\nName=Bodega Beasts\nComment=Catch and raise Beastkins\nExec="%s"\nIcon=applications-games\nCategories=Game;\nTerminal=false\n' "$cmd" > "$menu"

  echo "Done! Open Bodega Beasts from your app menu, or run: $cmd"
}

main "$@"
