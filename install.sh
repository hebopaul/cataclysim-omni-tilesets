#!/bin/sh
# Installs the tilesets in this collection into the Cataclysm: DDA game this folder is in.
# Put this folder inside your game folder (or its gfx folder), then run ./install.sh.
# Needs Python 3, which Linux and macOS almost always have.
cd "$(dirname "$0")" || exit 1
PY=python3; command -v $PY >/dev/null 2>&1 || PY=python
if ! command -v $PY >/dev/null 2>&1; then
  echo "Python 3 was not found. Install it with your package manager and run this again."
  exit 1
fi
exec $PY install.py "$@"
