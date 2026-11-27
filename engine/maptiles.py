"""Maps a tileset from this collection onto the game it is installed in.

The tileset (tilesets/<Name>/tileset) is complete and ours: every sheet and every sprite.
Nothing is drawn.  Installing:

  1. read the game's data (core and its mods) to see which monsters, items, furniture,
     terrain, traps, fields and vehicle parts this version defines
  2. each one with a sprite of its own in our tileset keeps it
  3. each one without: follow the game's own looks_like (and copy-from) chain, and the ids it was
     later renamed to (aliases.json), to something we have a sprite for, and add an entry for it
     that uses that sprite
  4. only for what is still left without a sprite: if the game's own copy of the base tileset
     (e.g. gfx/UltimateCataclysm) has one, take that sprite from the game (its sheet is added
     under another name).  This is the only time anything comes from the game.
  5. write the tileset to gfx/<Name> with those entries added, and report the coverage

Standard library only.
"""
import json
import os
import shutil
import struct

SEASONS = ("spring", "summer", "autumn", "winter")
PACKED_TXT = "tileset.txt.pack"
ALIASES = "aliases.json"   # id -> id with our sprite: renames, and how the tileset's own game shows things   # the tileset's tileset.txt, renamed so the game never lists the pack itself

ITEM_TYPES = {"ITEM", "GENERIC", "TOOL", "ARMOR", "TOOL_ARMOR", "COMESTIBLE", "GUN", "GUNMOD", "AMMO",
              "MAGAZINE", "BOOK", "CONTAINER", "ENGINE", "WHEEL", "BIONIC_ITEM", "BATTERY", "PET_ARMOR", "TOOLMOD"}
KINDS = {"MONSTER": "monster", "furniture": "furniture", "terrain": "terrain", "trap": "trap",
         "field_type": "field", "vehicle_part": "vpart"}


def kind_of(obj):
    t = obj.get("type")
    return "item" if t in ITEM_TYPES else KINDS.get(t)


SKIP_MODS = {"test_data", "standard_combat_test", "translate_dialogue"}   # test and tooling mods


def _mod_roots(game):
    """The bundled mods' folders, minus test mods and obsolete ones."""
    mods = os.path.join(game, "data", "mods")
    out = []
    for d in sorted(os.listdir(mods)) if os.path.isdir(mods) else []:
        info = None
        try:
            with open(os.path.join(mods, d, "modinfo.json"), encoding="utf-8") as f:
                data = json.load(f)
            info = next((o for o in (data if isinstance(data, list) else [data])
                         if isinstance(o, dict) and o.get("type") == "MOD_INFO"), None)
        except (OSError, ValueError):
            pass
        if not info:   # no modinfo.json: not a mod the game can load (e.g. a test folder)
            continue
        if (info.get("id") or info.get("ident") or "").lower() in SKIP_MODS or info.get("obsolete"):
            continue
        out.append(os.path.join(mods, d))
    return out


def read_game(game):
    """{(kind, id): [objects]} for everything drawable the game and its bundled mods define, in
    load order (a mod may redefine a core id; the core definition is kept too), abstract
    templates included (they only matter for copy-from)."""
    objs = {}
    roots = [os.path.join(game, "data", "json")] + _mod_roots(game)
    for root in roots:
        for d, _, files in os.walk(root):
            for f in sorted(files):
                if not f.endswith(".json"):
                    continue
                try:
                    with open(os.path.join(d, f), encoding="utf-8") as fh:
                        data = json.load(fh)
                except (OSError, ValueError):
                    continue
                for o in data if isinstance(data, list) else [data]:
                    k = kind_of(o) if isinstance(o, dict) else None
                    if not k:
                        continue
                    ids = o.get("id") or o.get("abstract")
                    for i in ids if isinstance(ids, list) else [ids]:
                        if isinstance(i, str):
                            objs.setdefault((k, i), []).append(o)
    return objs


def tile_id(kind, i):
    return "vp_" + i if kind == "vpart" else i   # the game always prefixes, even "vp_portal_tap"


def _defs(objs, kind, i):
    """Every definition of this id: of this kind first, else of any kind (a vehicle part can
    look like an item, furniture like terrain)."""
    if (kind, i) in objs:
        return [(kind, o) for o in objs[(kind, i)]]
    for k in ("item", "vpart", "furniture", "terrain", "monster", "trap", "field"):
        if (k, i) in objs:
            return [(k, o) for o in objs[(k, i)]]
    return []


def next_looks(objs, kind, i):
    """Where the game looks next for this object's sprite, for each of its definitions: its
    looks_like, or, without one, the object it was copied from (the game treats copy-from as
    looks_like when none is given).  A definition copied from its own id points back at the
    earlier definitions, which are searched anyway."""
    out = []
    for k, o in _defs(objs, kind, i):
        nxt = o.get("looks_like") or o.get("copy-from")
        if nxt and nxt != i:
            out.append((k, nxt))
    return out


def resolve(objs, have, kind, i, aliases=None):
    """The id of our sprite for this object: its own, or the nearest one along its looks_like /
    copy-from chains and the tileset's migrations (an id later renamed has its sprite under the
    new id), breadth first.  None when nothing reaches anything we have."""
    todo, seen = [(kind, i)], set()
    while todo:
        k, x = todo.pop(0)
        if (k, x) in seen:
            continue
        seen.add((k, x))
        for cand in (tile_id(k, x), x):
            if cand in have:   # its own sprite, or seasonal ones (<id>_season_summer, ...)
                return cand
        todo += next_looks(objs, k, x)
        if aliases and x in aliases:
            todo.append((k, aliases[x]))
    return None


def effective(objs, kind, i, key, default=None, depth=0):
    """A field's value as the game sees it: from the latest definition, else inherited through
    copy-from."""
    for o in reversed(objs.get((kind, i), [])):
        if key in o:
            return o[key]
        parent = o.get("copy-from")
        if parent and depth < 20:
            return effective(objs, kind, parent if parent != i else None, key, default, depth + 1)                 if parent != i else default
        return default
    return default


def drawable(objs, kind, i):
    """Things the game draws (the same rules the tileset was built with)."""
    if kind == "field":
        return bool(effective(objs, "field", i, "display_field", False))
    if kind == "trap":
        return not effective(objs, "trap", i, "always_invisible", False) and i != "tr_null"
    if kind in ("terrain", "furniture"):
        return not i.startswith(("t_region_", "f_region_")) and i not in ("t_null", "f_null")
    if kind == "item":
        return "PSEUDO" not in (effective(objs, "item", i, "flags", []) or [])
    if kind == "monster":
        return i != "mon_null"
    return True


def _ids(entry):
    i = entry["id"]
    return i if isinstance(i, list) else [i]


def is_ours(folder, name):
    try:
        with open(os.path.join(folder, "tileset.txt"), encoding="utf-8", errors="replace") as f:
            return any(l.strip().replace(" ", "") == "NAME:" + name for l in f)
    except OSError:
        return False


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[1:4] != b"PNG":
        raise ValueError("not a PNG: %s" % path)
    return struct.unpack(">II", head[16:24])


def sprite_count(tileset_dir, cfg):
    """How many sprites the game numbers in these sheets: each sheet is cut into
    sprite_width x sprite_height cells, row by row, and numbering runs on across sheets."""
    info = cfg["tile_info"][0]
    n = 0
    for sheet in cfg["tiles-new"]:
        w, h = png_size(os.path.join(tileset_dir, sheet["file"]))
        n += (w // sheet.get("sprite_width", info["width"])) * (h // sheet.get("sprite_height", info["height"]))
    return n


def _sprite_ints(spec):
    if isinstance(spec, int):
        yield spec
    elif isinstance(spec, list):
        for x in spec:
            yield from _sprite_ints(x)
    elif isinstance(spec, dict):
        yield from _sprite_ints(spec.get("sprite"))


def _entry_sprites(entry):
    for k in ("fg", "bg"):
        yield from _sprite_ints(entry.get(k))
    for a in entry.get("additional_tiles", []):
        yield from _entry_sprites(a)


def _renumber(entry, fn):
    def shift(spec):
        if isinstance(spec, int):
            return fn(spec)
        if isinstance(spec, list):
            return [shift(x) for x in spec]
        if isinstance(spec, dict) and "sprite" in spec:
            return dict(spec, sprite=shift(spec["sprite"]))
        return spec
    out = dict(entry)
    for k in ("fg", "bg"):
        if k in out:
            out[k] = shift(out[k])
    if "additional_tiles" in out:
        out["additional_tiles"] = [_renumber(x, fn) for x in out["additional_tiles"]]
    return out


def _index(cfg):
    entry_of, sheet_of = {}, {}
    for k, sheet in enumerate(cfg["tiles-new"]):
        for t in sheet.get("tiles", []):
            for i in _ids(t):
                entry_of[i], sheet_of[i] = t, k
    # the game looks for <id>_season_<season> before <id>: a seasonal sprite counts as the id's own
    have = set(entry_of) | {i.rsplit("_season_", 1)[0] for i in entry_of if "_season_" in i}
    return entry_of, sheet_of, have


def install(tileset_dir, game, out_dir, base=None):
    """Returns coverage over the game's drawable objects:
    {"total", "own", "mapped", "from_game", "none"}.

    own        : a sprite of ours under its own id
    mapped     : our sprite of what it looks like (looks_like / copy-from), or of the id it was
                 renamed to (aliases.json)
    from_game  : neither, but the game's own copy of the base tileset (gfx/<base>) has a sprite
                 for it (its own or along the same chains): that sprite is taken from the game.
                 This is the only time anything comes from the game.
    none       : nowhere; the game shows its fallback letter, as it would with its own tileset
    """
    with open(os.path.join(tileset_dir, "tile_config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    entry_of, sheet_of, have = _index(cfg)
    ours_total = sprite_count(tileset_dir, cfg)

    aliases = {}
    if os.path.exists(os.path.join(tileset_dir, ALIASES)):
        with open(os.path.join(tileset_dir, ALIASES), encoding="utf-8") as f:
            aliases = json.load(f)
    objs = read_game(game)

    def add(tid, target, e_of, place):
        for suffix in [""] + ["_season_" + x for x in SEASONS]:
            if target + suffix in e_of:
                place(tid + suffix, target + suffix)

    cov = {"total": 0, "own": 0, "mapped": 0, "from_game": 0, "none": 0}
    added, gaps = set(), []
    for (kind, i), defs in sorted(objs.items()):
        # an id core defines as an abstract template stays one, even if a mod "overrides" it
        if any(o.get("abstract") == i for o in defs) or not drawable(objs, kind, i):
            continue
        tid = tile_id(kind, i)
        cov["total"] += 1
        if tid in have:
            cov["own"] += 1
            continue
        target = resolve(objs, have, kind, i, aliases)
        if target is None:
            gaps.append((kind, i, tid))
            continue
        cov["mapped"] += 1
        if tid not in added:
            added.add(tid)
            add(tid, target, entry_of,
                lambda new, old: cfg["tiles-new"][sheet_of[old]]["tiles"].append(dict(entry_of[old], id=new)))

    # the gaps: take the sprite from the game's own base tileset, if it has one
    stock_dir = os.path.join(game, "gfx", base) if base else None
    imports = []   # (new id, stock entry, stock sheet index)
    if gaps and stock_dir and os.path.isfile(os.path.join(stock_dir, "tile_config.json")):
        with open(os.path.join(stock_dir, "tile_config.json"), encoding="utf-8") as f:
            scfg = json.load(f)
        s_entry, s_sheet, s_have = _index(scfg)
        for kind, i, tid in gaps:
            target = resolve(objs, s_have, kind, i, aliases)
            if target is None or tid in added:
                cov["none"] += target is None
                cov["from_game"] += target is not None
                continue
            added.add(tid)
            cov["from_game"] += 1
            add(tid, target, s_entry, lambda new, old: imports.append((new, s_entry[old], s_sheet[old])))
    else:
        cov["none"] += len(gaps)

    copies = []   # (stock file, file name in our tileset)
    if imports:
        # the stock sheets those sprites are on (and that the entries are listed under, which sets
        # their size and offset) are added after ours, renamed, and the entries pointed at them
        info = scfg["tile_info"][0]
        starts, n = [], 0
        for sh in scfg["tiles-new"]:
            starts.append(n)
            w, h = png_size(os.path.join(stock_dir, sh["file"]))
            n += (w // sh.get("sprite_width", info["width"])) * (h // sh.get("sprite_height", info["height"]))
        starts.append(n)

        def sheet_of_sprite(g):
            for k in range(len(scfg["tiles-new"])):
                if starts[k] <= g < starts[k + 1]:
                    return k
            raise ValueError("sprite %d is outside the game's %s sheets" % (g, base))
        need = sorted({k for _, e, k in imports} | {sheet_of_sprite(g) for _, e, _k in imports for g in _entry_sprites(e)})
        new_start, n, new_sheet = {}, ours_total, {}
        for k in need:
            sh = scfg["tiles-new"][k]
            name = "from_game_" + sh["file"]
            copies.append((sh["file"], name))
            keep = {x: sh[x] for x in sh if x not in ("tiles", "file", "ascii")}
            # sheets without their own size use the game's default; ours may differ, so be explicit
            keep.setdefault("sprite_width", info["width"])
            keep.setdefault("sprite_height", info["height"])
            new_sheet[k] = dict(keep, file=name, tiles=[])
            cfg["tiles-new"].append(new_sheet[k])
            new_start[k] = n
            n += starts[k + 1] - starts[k]

        def move(g):
            k = sheet_of_sprite(g)
            return new_start[k] + (g - starts[k])
        for new, e, k in imports:
            new_sheet[k]["tiles"].append(dict(_renumber(e, move), id=new))

    # write next to the destination, then swap it in: a failure never leaves half a tileset
    tmp = out_dir + ".installing"
    shutil.rmtree(tmp, ignore_errors=True)
    shutil.copytree(tileset_dir, tmp)
    for src, name in copies:
        shutil.copy2(os.path.join(stock_dir, src), os.path.join(tmp, name))
    if os.path.exists(os.path.join(tmp, PACKED_TXT)):
        os.replace(os.path.join(tmp, PACKED_TXT), os.path.join(tmp, "tileset.txt"))
    if os.path.exists(os.path.join(tmp, ALIASES)):   # only the installer needs it
        os.remove(os.path.join(tmp, ALIASES))
    with open(os.path.join(tmp, "tile_config.json"), "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=1)
    if os.path.isdir(out_dir):
        shutil.rmtree(out_dir)
    os.rename(tmp, out_dir)
    return cov
