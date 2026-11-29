"""Installs the tilesets in this collection into the Cataclysm: Dark Days Ahead game this folder
is in.  Put this folder inside your game folder (the one holding data and gfx), or inside its
gfx folder, then run install.bat (Windows) or ./install.sh (Linux / macOS).

    install.bat                  install every tileset in the collection
    install.bat UlticaOmni       only the ones named
    install.bat --list           what is in the collection
    install.bat --remove         uninstall

Each tileset is complete and ours (tilesets/<Name>/tileset).  Installing maps it onto your
game version: it reads which monsters, items, furniture, terrain and so on the game defines,
and gives anything without a sprite of its own the sprite of what it looks like (the game's own
looks_like).  Only what is still left without a sprite is taken from your game's own copy of
the tileset it is based on.  Then it puts the tileset in gfx/<Name>.  Nothing is drawn.  Run it
again after every game update.
"""
import argparse
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TILESETS = os.path.join(HERE, "tilesets")
sys.path.insert(0, os.path.join(HERE, "engine"))
import maptiles  # noqa: E402  (standard library only)


def is_game(path):
    return os.path.isdir(os.path.join(path, "data", "json")) and os.path.isdir(os.path.join(path, "gfx"))


def game_folder():
    """The game folder this collection was put in, at any depth (<game>/<this folder> or
    <game>/gfx/<this folder>)."""
    p = HERE
    while True:
        if is_game(p):
            return p
        parent = os.path.dirname(p)
        if parent == p:
            return None
        p = parent


def game_version(game):
    try:
        for line in open(os.path.join(game, "VERSION.txt"), encoding="utf-8", errors="replace"):
            if line.startswith("build number:"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return "unknown"


def collection():
    out = []
    for d in sorted(os.listdir(TILESETS)) if os.path.isdir(TILESETS) else []:
        try:
            info = json.load(open(os.path.join(TILESETS, d, "tileset.json"), encoding="utf-8"))
        except (OSError, ValueError):
            continue
        info["dir"] = os.path.join(TILESETS, d, "tileset")
        out.append(info)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="tilesets to install (default: all)")
    ap.add_argument("--list", action="store_true", help="list the tilesets in this collection")
    ap.add_argument("--remove", action="store_true", help="uninstall")
    a = ap.parse_args()

    all_ts = collection()
    if not all_ts:
        sys.exit("error: no tilesets found in %s" % TILESETS)
    if a.list:
        for t in all_ts:
            print("%-14s %-20s %s" % (t["name"], t["view"], t["summary"]))
        return 0
    chosen = all_ts
    if a.names:
        key = lambda s: s.lower().replace(" ", "")
        want = {key(n) for n in a.names}
        chosen = [t for t in all_ts if key(t["name"]) in want or key(t["view"]) in want]
        missing = want - {key(t["name"]) for t in chosen} - {key(t["view"]) for t in chosen}
        if missing:
            sys.exit("error: not in this collection: %s  (see --list)" % ", ".join(sorted(missing)))

    game = game_folder()
    if not game:
        sys.exit("error: this folder is not inside a Cataclysm: DDA game folder.\n"
                 "       Move it into your game folder (the one holding data and gfx) and run it again.")
    print("game    : %s  (version %s)\n" % (game, game_version(game)))

    failed = False
    for t in chosen:
        dest = os.path.join(game, "gfx", t["name"])
        if os.path.isdir(dest) and not maptiles.is_ours(dest, t["name"]):
            print("  %-20s NOT touched: %s exists and is a different tileset" % (t["view"], dest))
            failed = True
            continue
        if a.remove:
            if os.path.isdir(dest):
                shutil.rmtree(dest)
            print("  %-20s removed" % t["view"])
            continue
        try:
            c = maptiles.install(t["dir"], game, dest, t.get("base"))
        except (OSError, ValueError) as e:
            print("  %-20s FAILED: %s" % (t["view"], e))
            failed = True
            continue
        print("  %-20s installed in %s" % (t["view"], dest))
        print("  %-20s %d things in this game: %d with their own sprite, %d mapped to the sprite of"
              " what they look like, %d not in our tileset and taken from the game's %s, %d without"
              " (the game shows its fallback letter)"
              % ("", c["total"], c["own"], c["mapped"], c["from_game"], t["based_on"], c["none"]))
        o = c.get("overmap")
        if o:
            print("  %-20s overmap: %d kinds of terrain: %d with their own picture, %d with the picture of"
                  " what they look like, %d given the nearest picture we have, %d made to turn with"
                  " their building" % ("", o["total"], o["own"], o["looks_like"], o["added"], o["rotated"]))
        if c.get("record"):
            print("  %-20s what was taken from the game, and its credits: %s"
                  % ("", os.path.join(dest, c["record"])))
    if not a.remove and not failed:
        print("\nIn game: Settings > Graphics > Tileset, then pick one of the above."
              "\nRun this again after every game update.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
