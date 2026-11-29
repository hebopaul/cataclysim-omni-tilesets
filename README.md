# Cataclysm Omni Tilesets

Finally, all your tiles will be sprites. I've personally hated having letters fight me and half the game being like this and I understand that this is kind of unavoidable since every update keeps adding/changing items/furniture etc. 
So instead of just making another tileset, I decided to make something that is supposed to last and can be used with almost any version to **generate complete tilesets**. 

## Tilesets

I did this for two tilesets (Ultica and Chibi Ultica) for now, but might probably expand this in the future.

- **Ultica Omni**: the Ultica look.
- **Chibi Omni**: the Chibi Ultica look.
- **Ultica Iso Omni**: Ultica Omni for the game's isometric view, with walls and furniture in 3D ([attribution](tilesets/UlticaIsoOmni/ATTRIBUTION.md)).

## How to use it

1. Download it: on this page, click the green **Code** button, then **Download ZIP**.
2. Unzip it, and put the unzipped folder inside your game folder.
3. Double-click `install.bat` (on Linux or Mac, run `install.sh`).
4. Start the game and go to Settings → Graphics → Tileset, then pick **Ultica Omni** or **Chibi Omni**.

That's it. **You must run the `install` script again whenever you update the game!**.

*It uses Python so If you don't have it, the first run downloads a portable copy (about 15 MB) into this folder. Nothing gets installed on your system, and you only need internet that first time.*

## Why a script?

A tileset is basically a list that says "this thing gets this picture". The game looks each thing
up by its ID, and when it can't find one, it shows a letter instead.

The problem is that every game version has a different set of things. Updates add new ones,
rename old ones and remove others. Bright Nights and The Last Generation differ even more, and so
does every mod. A normal tileset is a fixed list, so it can only ever fully match one version.

Instead of shipping a separate tileset for every version, I ship all the pictures, and the
script writes the list for the game you actually have. It doesn't draw anything; it only matches
the pictures in this folder to your game. That's also why you run it again after an update: your
game changed, so the list has to be rebuilt.

## Which games it works with

- Any Cataclysm: Dark Days Ahead version, old or new, including experimentals.
- All the mods that come with your game: Aftershock, Magiclysm, Xedra Evolved, DinoMod, Mind
  Over Matter and the rest.
- Cataclysm: Bright Nights and Cataclysm: The Last Generation.

It checks which game you have and sets itself up for it, so it keeps working when you update.
Something brand new that nobody has drawn yet may still show as a letter, same as before.

## Removing it

Delete the `UlticaOmni` and `ChibiOmni` folders inside your game's `gfx` folder, then delete this folder.

## Licence

Free to use, share and change under
[CC-BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), the same licence as
Cataclysm and Ultica. There are a few exceptions; the main one is a single sprite in Chibi Omni,
from Dungeon Crawl Stone Soup, which is CC0. See [LICENSE](LICENSE) for how the tilesets and
the installer are licensed.

The tilesets are built on other people's work. Who made what, and what I changed, is listed in
each tileset's attribution file:

- [Ultica Omni attribution](tilesets/UlticaOmni/ATTRIBUTION.md)
- [Chibi Omni attribution](tilesets/ChibiOmni/ATTRIBUTION.md)

If the install script borrows sprites from your game's own Ultica or Chibi Ultica (step 4 below),
it notes what it took, and the game's credits for it, in `FROM_GAME.txt` inside the installed
tileset.

## How it works

The folder comes with the full tileset already made: all of Ultica, plus the thousands of
pictures I generated in the same style for everything Ultica is missing, across many game versions
and forks. The install script just matches those pictures to your game:

1. It reads your game's files to see which monsters, items, furniture and so on your version
   (and its mods) actually has.
2. Everything that has its own picture in the tileset gets it.
3. If something doesn't, but the game says it looks like something else (or it's just an old
   thing that got renamed), it gets that picture instead.
4. If something is still missing and your game's own Ultica happens to have a picture for it,
   it borrows that one.
5. On the world map, anything with no picture of its own or of what it looks like gets the
   closest one the tileset has (a roof, a parking lot, a basement, a plain building) instead of
   a letter, and the pieces of big buildings turn with the building when the game rotates it.
6. It saves the result as a new tileset in your game's `gfx` folder. Nothing else in your
   game is touched.

Every game update can add, rename or remove things, which is why you run it again after
updating: it re-checks your game and matches everything up again.

The monsters and items Ultica has no picture for were drawn with an image AI running locally,
kept to Ultica's look and sizes (starting from Ultica's own sprites where it has a similar one),
and every one was picked by hand.

Chibi Omni works the same way, with Chibi Ultica in place of Ultica. The monsters Chibi Ultica
has no picture for were drawn with an image AI running locally, starting from Chibi Ultica's own
sprites so they keep its look, and every one was picked by hand.
