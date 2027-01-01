#!/usr/bin/env bash
# Installs Bodega Beasts on Linux.
#   bash install.sh                 download the newest release and install it
#   bash install.sh FILE.tar.gz     install from a file you already have
#   bash install.sh --uninstall     remove the game (your save is kept)
set -euo pipefail

# Tell the desktop that its app list changed, so the game shows up right away.
refresh_menu() {
  if command -v update-desktop-database >/dev/null; then update-desktop-database "$1/applications" >/dev/null 2>&1 || true; fi
  if command -v gtk-update-icon-cache >/dev/null; then gtk-update-icon-cache -qtf "$1/icons/hicolor" >/dev/null 2>&1 || true; fi
  if command -v kbuildsycoca6 >/dev/null; then kbuildsycoca6 >/dev/null 2>&1 || true; fi
}

# Docs/icon.png, kept here so the installer works on its own.
icon_data() { cat <<'ICON'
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
RK5CYII=
ICON
}

main() {
  local repo="dethgaming589/bodega-beasts" file="BodegaBeasts-Linux.tar.gz"
  local data="${XDG_DATA_HOME:-$HOME/.local/share}"
  local dir="$data/BodegaBeasts" cmd="$HOME/.local/bin/bodega-beasts" menu="$data/applications/bodega-beasts.desktop"
  local icon="$data/icons/hicolor/256x256/apps/bodega-beasts.png"

  if [ "${1:-}" = "--uninstall" ]; then
    rm -rf -- "$dir"; rm -f -- "$cmd" "$menu" "$icon"
    refresh_menu "$data"
    echo "Bodega Beasts was removed. Your save was kept."
    return
  fi

  [ "$(uname -s)-$(uname -m)" = "Linux-x86_64" ] || { echo "This version needs 64-bit Linux on an Intel or AMD computer." >&2; return 1; }
  mkdir -p "$data" "$(dirname "$cmd")" "$(dirname "$menu")" "$(dirname "$icon")"
  # Work next to the final folder, so an interrupted install never breaks an existing one.
  tmp="$(mktemp -d "$data/.bodega-beasts.XXXXXX")"
  trap 'rm -rf -- "$tmp"' EXIT

  local pack="${1:-}"
  if [ -z "$pack" ]; then
    pack="$tmp/$file"
    local url="https://github.com/$repo/releases/latest/download" sums="$tmp/SHA256SUMS" want got
    echo "Downloading Bodega Beasts..."
    if ! { curl -fsL -o "$sums" "$url/SHA256SUMS" && curl -fL --progress-bar -o "$pack" "$url/$file"; }; then
      # A private repo needs the GitHub command, signed in to an account that can see it.
      if command -v gh >/dev/null && gh auth status >/dev/null 2>&1; then
        gh release download -R "$repo" -p "$file" -p SHA256SUMS -D "$tmp" --clobber
      else
        echo "Could not download the game. Check your internet connection and try again." >&2
        echo "If the repo is private, install the GitHub CLI and run: gh auth login" >&2
        return 1
      fi
    fi
    echo "Checking the download..."
    want="$(awk -v f="$file" '$2 == f || $2 == "*" f { print $1; exit }' "$sums")"
    got="$(sha256sum "$pack" | cut -d' ' -f1)"
    if [ -z "$want" ] || [ "$want" != "$got" ]; then
      echo "The download is damaged or incomplete, so nothing was installed. Please run the command again." >&2
      return 1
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
  printf '[Desktop Entry]\nType=Application\nName=Bodega Beasts\nComment=Catch and raise Beastkins\nExec="%s"\nIcon=%s\nCategories=Game;\nTerminal=false\nStartupWMClass=BodegaBeasts-Linux-Shipping\n' "$cmd" "$icon" > "$menu"
  icon_data | base64 -d > "$icon"
  refresh_menu "$data"

  echo "Done! Search for Bodega Beasts in your app launcher (it is under Games), or run: $cmd"
}

main "$@"
