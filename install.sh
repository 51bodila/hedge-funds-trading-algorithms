#!/bin/sh
# Installer for macOS and Linux.
#
#   curl -fsSL https://raw.githubusercontent.com/51bodila/hedge-funds-trading-algorithms/main/install.sh | bash
#
# What it does (safe to run again, it only updates what it made):
#   1. Finds Python 3.10 or newer. If there is none, it gets one with uv, using the official installer from astral.sh.
#   2. Puts the repo in ~/.trading-algorithms/app and its packages in ~/.trading-algorithms/venv.
#   3. Adds the command ~/.local/bin/algo, and one PATH line to your shell file if it is needed.
#   4. Starts `algo`.
#
# It never uses sudo. To remove everything, delete ~/.trading-algorithms and ~/.local/bin/algo.
#
# Optional: ALGO_HOME=/some/dir   ALGO_NO_RUN=1   ALGO_NO_MODIFY_PATH=1   ALGO_ARCHIVE_URL=<another .tar.gz>
set -eu

main() {
  URL="${ALGO_ARCHIVE_URL:-https://github.com/51bodila/hedge-funds-trading-algorithms/archive/refs/heads/main.tar.gz}"
  DIR="${ALGO_HOME:-$HOME/.trading-algorithms}"
  BIN="$HOME/.local/bin"
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT

  say "Looking for Python 3.10 or newer"
  PY=""
  for c in python3 python3.14 python3.13 python3.12 python3.11 python3.10; do
    if command -v "$c" >/dev/null 2>&1 &&
       "$c" -c 'import sys, venv, ensurepip; sys.exit(sys.version_info < (3, 10))' >/dev/null 2>&1; then PY="$c"; break; fi
  done

  say "Downloading the algorithms"
  curl -fsSL --retry 3 -o "$TMP/repo.tar.gz" "$URL" || die "The download failed. Check your connection and run the command again."
  mkdir -p "$TMP/app" "$DIR" "$BIN"
  tar -xzf "$TMP/repo.tar.gz" -C "$TMP/app" --strip-components 1
  [ -f "$TMP/app/algo.py" ] || die "The download is not the algorithms repo."
  rm -rf "$DIR/app"
  mv "$TMP/app" "$DIR/app"

  say "Installing the packages (numpy, pandas, yfinance)"
  if [ -n "$PY" ]; then
    "$PY" -m venv "$DIR/venv"
    "$DIR/venv/bin/python" -m pip install -q --disable-pip-version-check -e "$DIR/app[stocks]"
  else
    UV="$(command -v uv || true)"
    if [ -z "$UV" ]; then
      curl -fsSL https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="$DIR/uv" UV_NO_MODIFY_PATH=1 sh
      UV="$DIR/uv/uv"
    fi
    "$UV" venv -q --clear --python 3.12 "$DIR/venv"
    "$UV" pip install -q --python "$DIR/venv/bin/python" -e "$DIR/app[stocks]"
  fi

  printf '#!/bin/sh\nexec "%s/venv/bin/python" "%s/app/algo.py" "$@"\n' "$DIR" "$DIR" > "$BIN/algo"
  chmod +x "$BIN/algo"
  case ":$PATH:" in
    *":$BIN:"*) ;;
    *) if [ -z "${ALGO_NO_MODIFY_PATH:-}" ]; then
         case "${SHELL:-}" in */zsh) RC="$HOME/.zshrc" ;; */bash) RC="$HOME/.bashrc" ;; *) RC="$HOME/.profile" ;; esac
         LINE='export PATH="$HOME/.local/bin:$PATH"  # added by the trading algorithms installer'
         grep -qsF "$LINE" "$RC" || printf '\n%s\n' "$LINE" >> "$RC"
         say "Added ~/.local/bin to your PATH in $RC. Open a new terminal to use the algo command."
       fi ;;
  esac

  say "Done. Try: algo list, algo show 42, algo best --crypto"
  if [ -z "${ALGO_NO_RUN:-}" ] && [ -t 1 ] && [ -r /dev/tty ]; then "$BIN/algo" < /dev/tty; fi
}

say() { printf '\n==> %s\n' "$*"; }
die() { printf '\nError: %s\n' "$*" >&2; exit 1; }

main
