# Ultica Iso Omni: attribution

Ultica Iso Omni is the isometric version of Ultica Omni, an adaptation of other people's work. This file lists every source we know of,
what we took from it and what we changed. The upstream records themselves follow under
[Upstream records](#upstream-records), copied without changes to their wording.

None of the people or projects below made Ultica Omni or Ultica Iso Omni or endorse them. The upstream credits name
the people who worked on those projects. Being named there does not mean someone took part in
Ultica Omni or Ultica Iso Omni.

Licence: CC BY-SA 3.0, except where noted. See [LICENSE.txt](LICENSE.txt).

## Sources

### 1. Ultica (Ultimate Cataclysm)

- **Artists:** the contributors to the CDDA-Tilesets project. Each sprite folder upstream has its
  own credits file; all 432 of them are in [Record A](#record-a-ultica-per-sprite-credits).
  Ultica's `tileset.txt` credits the filler trees to Yar (from opengameart.org), edited by
  I-am-Erk ([Record B](#record-b-ultica-tilesettxt)).
- **Where from:**
  - The sheets in our pack come from `gfx/UltimateCataclysm` in these game builds:
    - Cataclysm: Bright Nights 2026-11-27-0343,
      [commit 9290411](https://github.com/cataclysmbn/Cataclysm-BN/commit/9290411fe019a02ce663820cbeec94904f45513d).
      This is the main build.
    - Cataclysm: Dark Days Ahead, for sprites that only these copies have:
      - 2026-11-27-0834, [commit db8edfa](https://github.com/CleverRaven/Cataclysm-DDA/commit/db8edfa34ae3affbc668aea232f86bc38d31daca)
      - 2026-09-19-2324, [commit 7b2efa5](https://github.com/CleverRaven/Cataclysm-DDA/commit/7b2efa5cea38e4d4d97dd0e63b28b9148623da59)
      - 2024-11-23-1857, [commit 78fd6e3](https://github.com/CleverRaven/Cataclysm-DDA/commit/78fd6e3af9fd75b2e6f0b1c603ce34c7ab222610)
      - 2023-03-01-0054, [commit d6ec466](https://github.com/CleverRaven/Cataclysm-DDA/commit/d6ec466140839dd70c1a43671eb4a08b007695c2)
    - Cataclysm: There Is Still Hope 2023-10-25-1757,
      [commit b1cfdb2](https://github.com/Cataclysm-TISH-team/Cataclysm-TISH/commit/b1cfdb2b7eb7df9597c17ee2b0fc5bff7be845d9),
      for the one set only its copy has: an older version of Ultica's chicken-wire fence, used for
      `t_chickenwire_fence_summer_season`. The CDDA-Tilesets history shows that fence added and
      fixed by hoasd1 in 2023 (commits 669dca1, 22bb2ef and 8b5dda9); its folder has no credits
      file of its own.
  - The credits come from the source repository, <https://github.com/I-am-Erk/CDDA-Tilesets>, at
    [commit eab55f0](https://github.com/I-am-Erk/CDDA-Tilesets/tree/eab55f0e2e4686345e1fbc4b1ce8f2bb1b459bed)
    (2026-11-25).
- **Licence:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), as the repository
  and the games state ([Record C](#record-c-licence-notices)).
- **Third-party material inside Ultica:** some upstream credits say a sprite was rendered from, or
  based on, outside material. Examples:
  - 3D models from sketchfab.com and blendswap.com;
  - a CC BY 2.0 photo by oatsy40 (stained glass window);
  - OpenGameArt art (LPC food by bluecarrot16, a fire animation);
  - Wikimedia Commons and publicdomainpictures.net images.

  These notes are kept in Record A as written. Where they give no licence, we have not checked the
  terms of the outside material and do not claim any; we pass Ultica on as its maintainers publish
  it.
- **Used in Ultica Omni:**
  - the base sheets: `small.png`, `normal.png`, `tall.png`, `human_body*.png`, `centered.png`,
    `large*.png`, `huge.png`, `giant.png`, `incomplete*.png` and `filler*.png`;
  - Ultica sprites copied onto `omni_*` and `omni_extra_*`.
- **What we changed:**
  - added entries that reuse Ultica sprites for things that look the same;
  - copied sprites from other game versions' Ultica onto our own sheets;
  - made new sprites from Ultica's, as described under [Our own work](#our-own-work).

### 2. Sprites from Cataclysm: Bright Nights mods (`mod_tileset`)

Bright Nights ships sprites for Ultica with some mods. Ours come from its build
[9290411](https://github.com/cataclysmbn/Cataclysm-BN/commit/9290411fe019a02ce663820cbeec94904f45513d)
(2026-11-27-0343). We copied them from the mods' sheets onto our sheets `mod_<mod>_<n>.png`,
without editing them.

| Mod | Files in Bright Nights | Mod author (modinfo) | Who drew the sprites | Licence | Our sheets |
|---|---|---|---|---|---|
| Arcana and Magic Items | `data/mods/Arcana_BN/mod_tileset/arcana_expan_ultica_*.png` | Chaosvolt | **Unresolved:** not recorded | CC BY-SA 3.0 (the mod's `documentation/LICENSE.txt` and its modinfo) | `mod_Arcana_2.png` to `mod_Arcana_5.png` (92 entries) |
| Tankmod (in Bright Nights' core data) | `data/json/external_tileset/Tankmod/Tankmod_Revived_*.png` | none (core data) | **Unresolved:** not recorded | CC BY-SA 3.0 (Bright Nights' `LICENSE.txt`) | `mod_core_0.png`, `mod_core_1.png` (77 entries) |
| Mythical Martial Arts | `data/mods/MMA/MMA_normal.png` | Photoloss (maintainer Hymore246) | **Unresolved:** not recorded | CC BY-SA 3.0 (Bright Nights' `LICENSE.txt`) | `mod_MMA_6.png` (1 entry) |
| Crazy Cataclysm | `data/mods/CrazyCataclysm/crazy_monsters*.png` | "Kevin" | **Unresolved:** not recorded | CC BY-SA 3.0 (Bright Nights' `LICENSE.txt`) | `mod_crazy_cataclysm_7.png`, `mod_crazy_cataclysm_8.png` (4 entries) |

The mod authors are as their modinfo names them; we do not know whether they drew the sprites.
The modinfo files, Arcana's licence and Bright Nights' licence notice are in
[Record D](#record-d-bright-nights-mods).

Cataclysm++ is not in this tileset. No mod in any supported game ships Ultica sprites for it.

### 3. The games

We read the games' data (names, descriptions, `looks_like` and so on) to decide which sprite goes
where. No game data is included, apart from the tileset sheets listed above. The games' licence
notices, which cover the tilesets they ship, are in [Record C](#record-c-licence-notices):

- [Cataclysm: Dark Days Ahead](https://github.com/CleverRaven/Cataclysm-DDA), build 2026-11-27-0834.
- [Cataclysm: Bright Nights](https://github.com/cataclysmbn/Cataclysm-BN), commit 9290411.
- [Cataclysm: The Last Generation](https://github.com/Cataclysm-TLG/Cataclysm-TLG), build 2026-11-27-2335,
  [commit 7d43360](https://github.com/Cataclysm-TLG/Cataclysm-TLG/commit/7d43360e8fa103fc37f2212144c05bea8ff69bb8).
  It ships no Ultica, so Ultica Omni's entries for it reuse the Bright Nights copy.
- [Cataclysm: Arsenic and Old Lace](https://github.com/josihosi/Cataclysm-AOL), build 2026-11-22-0010,
  [commit e414889](https://github.com/josihosi/Cataclysm-AOL/commit/e4148899bd9320f69d1ab74aad10ba9fc3757eb0).
- [Cataclysm: There Is Still Hope](https://github.com/Cataclysm-TISH-team/Cataclysm-TISH), build 2023-10-25-1757,
  [commit b1cfdb2](https://github.com/Cataclysm-TISH-team/Cataclysm-TISH/commit/b1cfdb2b7eb7df9597c17ee2b0fc5bff7be845d9).
- [Cataclysm: Era Of Decay](https://github.com/AtomicFox556/Cataclysm-EOD), build 2024-02-05-0550,
  [commit 97a5480](https://github.com/AtomicFox556/Cataclysm-EOD/commit/97a5480a5ade53c03284bc1f6eb4f205cfdd412e).

## Ultica Iso Omni: the isometric version

Ultica Iso Omni is Ultica Omni (everything listed in this file) redrawn for the game's isometric
view. Every sprite in it comes from Ultica Omni; nothing is taken from the game's own Ultica_iso.
It is released under CC BY-SA 3.0, like Ultica Omni.

- **Ground** (terrain you walk on, ground fields such as blood, traps, vehicle parts): Ultica Omni's
  top-down sprites, turned into the isometric diamond by script.
- **Walls, doors and windows:** built by script as blocks 64 px high, with Ultica Omni's sprite on
  top and the wall's own texture on the sides. Doors and windows are drawn into the side by script.
- **Fences and railings:** drawn by script in the colours of Ultica Omni's sprite.
- **Box-shaped furniture, tables, beds and seats:** built by script as boxes and simple shapes,
  textured and coloured from Ultica Omni's sprite.
- **Other furniture** without AI art: Ultica Omni's sprite unchanged, standing on the tile.
- **AI-assisted furniture**, for the other shaped furniture (the files `iso_*.png` hold them along
  with the script-built pieces):
  - Made with image models run locally in ComfyUI: FLUX.2 [klein] 4B Base by Black Forest Labs
    (Apache License 2.0, <https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4b-fp8>) with
    fal's 2x2 sprite-sheet LoRA (Apache License 2.0,
    <https://huggingface.co/fal/flux-2-klein-4b-spritesheet-lora>). The models themselves are not
    included.
  - Each was started from Ultica Omni's own sprite of that piece, with the piece's name or a short
    description of it in the prompt. The model drew it from two isometric angles; a script cut the views out, scaled them to the tile, pulled their colours
    towards the source sprite's and outlined them. The model draws no back views, so a piece
    turned away from the viewer shows its front.
- **Everything that stands** (creatures, characters and clothing, items, plants and trees, fire,
  smoke and the like): Ultica Omni's sprites unchanged, placed upright on the tile.

## Our own work (Ultica Omni)

These are on the `omni_*` and `omni_extra_*` sheets. All of it is an adaptation of the sprites
above and is released under CC BY-SA 3.0. It falls into four groups.

- **AI-assisted sprites**, for the monsters and items Ultica has no sprite for.
  - Made with an image model run locally: Z-Image Turbo in ComfyUI.
  - Each was started from an existing sprite of a similar thing where there was one, and otherwise
    from a text description based on the game's description. The starting sprite was normally
    Ultica's own; in a few cases it may have been a Bright Nights mod sprite (source 2).
  - Every one was picked by hand from several candidates, then scaled and placed to Ultica's sizes.
- **Edited Ultica sprites:** recoloured, combined or cropped by our build scripts. This covers:
  - variants such as scorched or shady zombies;
  - characters put together from Ultica body parts;
  - mutation overlays tinted and faded from Ultica's own;
  - hair colour variants.
- **Sprites drawn by script** in Ultica's style, for a few things where neither of the above
  worked.
- **Unchanged Ultica sprites** from the other game versions listed above.

## The installer

On a game version the pack was not built for, the installer can borrow a sprite from the game's
own copy of the base tileset. It does this only for something the pack cannot show at all.
Borrowed sheets are named `from_game_*.png`. What was taken, and the game's own credits for it,
are written to `FROM_GAME.txt` in the installed tileset, separate from this file.

## Upstream records

Copied without changing their wording (line endings aside). Where only part of a file is relevant, it is marked as an excerpt and the rest is left out. Upstream's per-sprite credits are those projects' own records; they are reproduced as found, including any outside sources and licences they name.

### Record A: Ultica per-sprite credits

From <https://github.com/I-am-Erk/CDDA-Tilesets>, commit `eab55f0e2e4686345e1fbc4b1ce8f2bb1b459bed`, folder `gfx/UltimateCataclysm`.

432 credit files, 171 different texts. Each text is listed once, under every folder of `gfx/UltimateCataclysm` it was found in (the file name is shown when it is not `credits.txt`).

- `pngs_fillergiant_96x96`

  ```text
  Chestnut, hickory, and pine tree by Yar, modified by I-am-Erk.
  ```

- `pngs_giant_96x96/monsters/mon_mantis_mega`

  ```text
  Mylie, Dribnet, Pixray
  ```

- `pngs_giant_96x96/monsters/mon_stag_beetle_mega`, `pngs_large_64x64/monsters/mon_stag_beetle_giant`, `pngs_normal_32x32/monsters/mon_stag_beetle_small`

  ```text
  Mylie
  ```

- `pngs_giant_96x96/terrain/t_tree_beech/credit.txt`

  ```text
  Original tree sprite by AlbertTheTerrible for Mushroom Dreams tileset
  Recoloured, resized, palette reduced, shadow redrawn, and canopy shape altered by i-am-erk for ultica
  ```

- `pngs_giant_96x96/terrain/t_tree_cottonwood`, `pngs_giant_96x96/terrain/t_tree_cottonwood_harvested`

  ```text
  Ali-Anomma
  recolours by I-am-Erk
  ```

- `pngs_giant_96x96/terrain/t_tree_elm`

  ```text
  I-am-Erk
  ```

- `pngs_giant_96x96/terrain/t_tree_maple`, `pngs_human_body_32x36/overlay/worn/diving_gear`, `pngs_human_body_32x36/overlay/worn/kasaya`, `pngs_human_body_32x36/overlay/worn/survivor_gear`, `pngs_normal_32x32/overlay/worn/diving_gear`, `pngs_normal_32x32/overmap/dirt_road`, `pngs_normal_32x32/overmap/road`, `pngs_normal_32x32/terrain/t_water_hot`, `pngs_small_20x20/items/plants_and_foods/acepleiades`

  ```text
  acepleiades
  ```

- `pngs_huge_64x96/monsters/mon_amigara_horror`, `pngs_human_body_32x36/overlay/wielded/rm42_wielded`, `pngs_human_body_plus_32x48/monsters/mon_blank`, `pngs_incomplete_32x32/vehicle/wooden frames`

  ```text
  chronchitis
  ```

- `pngs_huge_64x96/monsters/mon_bee_mega`, `pngs_human_body_32x36/overlay/wielded/by_hoasd1`, `pngs_human_body_32x36/overlay/wielded/manhole_cover`, `pngs_incomplete_32x32/magiclysm/broken_claygolem`, `pngs_incomplete_32x32/magiclysm/broken_irongolem`, `pngs_incomplete_32x32/magiclysm/broken_plasticgolem`, `pngs_incomplete_32x32/magiclysm/broken_stonegolem`, `pngs_incomplete_32x32/magiclysm/demon_chitin_plate`, `pngs_incomplete_32x32/magiclysm/demon_spider_lair`, `pngs_incomplete_32x32/magiclysm/f_alembic`, `pngs_incomplete_32x32/magiclysm/magic_cabin`, `pngs_incomplete_32x32/magiclysm/mon_demon_spiderling`, `pngs_incomplete_32x32/magiclysm/t_demon_web_wall`, `pngs_incomplete_32x32/monsters/mon_raccoon`, `pngs_incomplete_body_plus_32x48/magiclysm/f_huge_mana_crystal`, `pngs_incomplete_body_plus_32x48/magiclysm/f_orrery`, `pngs_incomplete_giant_96x96/magiclysm/mon_demon_spider_queen`, `pngs_incomplete_large_64x64/magiclysm/mon_demon_spider`, `pngs_incomplete_large_64x64/magiclysm/wizard_tower1`, `pngs_incomplete_large_64x64/magiclysm/wizard_tower2`, `pngs_incomplete_small_20x20/magiclysm/bundle_demon_chitin_piece`, `pngs_incomplete_small_20x20/magiclysm/corpse_mon_demon_spiderling`, `pngs_incomplete_small_20x20/magiclysm/crystallized_mana`, `pngs_incomplete_small_20x20/magiclysm/demon_chitin_piece`, `pngs_incomplete_small_20x20/magiclysm/demon_spider_fang`, `pngs_incomplete_small_20x20/magiclysm/small_mana_crystal`, `pngs_incomplete_tall_32x64/magiclysm/mon_claygolem`, `pngs_incomplete_tall_32x64/magiclysm/mon_irongolem`, `pngs_incomplete_tall_32x64/magiclysm/mon_plasticgolem`, `pngs_incomplete_tall_32x64/magiclysm/mon_stonegolem`, `pngs_large_64x64/furniture/f_butcher_rack`, `pngs_large_64x64/furniture/f_fireman_cabinet_o`, `pngs_large_64x64/furniture/f_smoking_rack`, `pngs_large_64x64/furniture/f_smoking_rack_active`, `pngs_large_64x64/furniture/f_spinwheel`, `pngs_large_64x64/furniture/f_spinwheel_cordage`, `pngs_large_64x64/furniture/f_spinwheel_leather`, `pngs_large_64x64/monsters/mon_wasp_guard`, `pngs_large_64x64/monsters/mon_wasp_mega`, `pngs_large_64x64/monsters/mon_wasp_queen`, `pngs_large_64x64/terrain/t_pit_straw`, `pngs_normal_32x32/appliances/ap_box_battery_charger`, `pngs_normal_32x32/appliances/ap_drill_press`, `pngs_normal_32x32/appliances/ap_hydraulic_press`, `pngs_normal_32x32/furniture/by_hoasd1`, `pngs_normal_32x32/furniture/f_archery_bale_target`, `pngs_normal_32x32/furniture/f_beverly_shear`, `pngs_normal_32x32/furniture/f_carrot_wild`, `pngs_normal_32x32/furniture/f_clay_kiln`, `pngs_normal_32x32/furniture/f_fiber_mat`, `pngs_normal_32x32/furniture/f_manual_tire_changer`, `pngs_normal_32x32/furniture/f_scutch_breaker`, `pngs_normal_32x32/furniture/f_sign_warning`, `pngs_normal_32x32/furniture/f_wind_vane`, `pngs_normal_32x32/items/adobe_pallet_done`, `pngs_normal_32x32/items/adobe_pallet_full`, `pngs_normal_32x32/items/beverly_shear`, `pngs_normal_32x32/items/box_battery_charger`, `pngs_normal_32x32/items/drill_press`, `pngs_normal_32x32/items/freezer`, `pngs_normal_32x32/items/hydraulic_press`, `pngs_normal_32x32/items/manual_tire_changer`, `pngs_normal_32x32/monsters/mon_bee_small`, `pngs_normal_32x32/monsters/mon_goat`, `pngs_normal_32x32/monsters/mon_goat_kid`, `pngs_normal_32x32/monsters/mon_wasp_pupa`, `pngs_normal_32x32/monsters/mon_wasp_small_guard`, `pngs_normal_32x32/overmap/crashed_airliner`, `pngs_normal_32x32/overmap/cs_private_park`, `pngs_normal_32x32/overmap/cs_public_art_piece`, `pngs_normal_32x32/overmap/cs_public_space`, `pngs_normal_32x32/overmap/lab_subway_vent_shaft`, `pngs_normal_32x32/overmap/lighthouse`, `pngs_normal_32x32/overmap/missile_silo`, `pngs_normal_32x32/overmap/parking_lot`, `pngs_normal_32x32/overmap/sub_station`, `pngs_normal_32x32/overmap/trail_small`, `pngs_normal_32x32/terrain/t_bollard`, `pngs_normal_32x32/terrain/t_floor_primitive`, `pngs_normal_32x32/terrain/t_manhole`, `pngs_normal_32x32/terrain/t_manhole_cover`, `pngs_normal_32x32/terrain/t_wall_rammed_earth`, `pngs_small_20x20/items/adobe_brick`, `pngs_small_20x20/items/block_and_tackle`, `pngs_small_20x20/items/by_hoasd1`, `pngs_small_20x20/items/decorative_wreath`, `pngs_small_20x20/items/fiber_mat`, `pngs_small_20x20/items/grip_hook`, `pngs_small_20x20/items/mortar_adobe`, `pngs_small_20x20/items/mortar_build`, `pngs_small_20x20/items/mortar_lime`, `pngs_small_20x20/items/soft_adobe_brick`, `pngs_tall_32x64/furniture/by_hoasd1`, `pngs_tall_32x64/furniture/f_pallet_brick`, `pngs_tall_32x64/furniture/f_pallet_brick_adobe`, `pngs_tall_32x64/furniture/f_pallet_cement`, `pngs_tall_32x64/furniture/f_stack_plank`, `pngs_tall_32x64/furniture/f_utility_pole`, `pngs_tall_32x64/overmap/crashed_airliner`, `pngs_tall_32x64/overmap/lighthouse`, `pngs_tall_32x64/overmap/wind_turbine`, `pngs_tall_32x64/terrain/t_backboard`

  ```text
  hoasd1
  ```

- `pngs_huge_64x96/monsters/mon_triffid_heart`

  ```text
  ACEPLEIADES and Kashou
  ```

- `pngs_human_body_32x36/mods/magiclysm/overlay/wielded/magi_staff_greater`, `pngs_human_body_32x36/mods/magiclysm/overlay/wielded/magi_staff_lesser`, `pngs_human_body_32x36/mods/magiclysm/overlay/wielded/magi_staff_minor`, `pngs_human_body_32x36/overlay/bionics/bio_blade_weapon`, `pngs_human_body_32x36/overlay/worn/haori`, `pngs_human_body_plus_32x48/overlay/worn/wizard_hat_costume`, `pngs_large_64x64/mods/my_sweet_cataclysm/monsters/gum spiders`, `pngs_small_20x20/mods/magiclysm/item/magi_staff_greater`, `pngs_small_20x20/mods/magiclysm/item/magi_staff_lesser`, `pngs_small_20x20/mods/magiclysm/item/magi_staff_minor`

  ```text
  MedievalYeetMachine
  ```

- `pngs_human_body_32x36/overlay/hair/Curls`, `pngs_human_body_32x36/overlay/hair/Puffs`

  ```text
  7erracotta
  ```

- `pngs_human_body_32x36/overlay/mutations/gastropod_foot`

  ```text
  Creme De La Peen
  ```

- `pngs_human_body_32x36/overlay/wielded/ace_cutting`, `pngs_human_body_32x36/overlay/wielded/tools_by_ace`, `pngs_human_body_32x36/overlay/wielded/weapons_by_ace`, `pngs_human_body_32x36/overlay/wielded/weapons_by_ace/throwing_axe`, `pngs_human_body_32x36/overlay/wielded/weapons_by_ace/throwing_stick`, `pngs_human_body_32x36/overlay/wielded/weapons_by_ace/tonfa`, `pngs_human_body_plus_32x48/monsters/kevlar_zombie`, `pngs_human_body_plus_32x48/monsters/screecher_zombie`, `pngs_human_body_plus_32x48/monsters/shrieker_zombie`, `pngs_human_body_plus_32x48/overlay/wielded/umbrella`, `pngs_large_64x64/monsters/gasoline_zombie`, `pngs_large_64x64/monsters/giant_slug`, `pngs_large_64x64/monsters/jawed terror`, `pngs_large_64x64/monsters/shocker_brute`, `pngs_large_64x64/monsters/sludge_crawler`, `pngs_large_64x64/monsters/spiders`, `pngs_large_64x64/monsters/vine_beast`, `pngs_large_64x64/monsters/zombie_wrestler`, `pngs_normal_32x32/furniture/crops`, `pngs_normal_32x32/furniture/deployed_rollmats`, `pngs_normal_32x32/furniture/f_leather_tarp`, `pngs_normal_32x32/furniture/f_plastic_groundsheet`, `pngs_normal_32x32/furniture/lily_pad`, `pngs_normal_32x32/furniture/sandbag_barricade`, `pngs_normal_32x32/items/leather_tarp`, `pngs_normal_32x32/items/rollmats`, `pngs_normal_32x32/items/tarpaulin`, `pngs_normal_32x32/monsters/animals/bat`, `pngs_normal_32x32/monsters/animals/blinky`, `pngs_normal_32x32/monsters/animals/mink`, `pngs_normal_32x32/monsters/animals/rattlesnake`, `pngs_normal_32x32/monsters/animals/sewer_snake`, `pngs_normal_32x32/terrain/f_earthbag_half`, `pngs_normal_32x32/terrain/splitrail`, `pngs_normal_32x32/terrain/t_pit_shallow`, `pngs_normal_32x32/terrain/t_sewage`

  ```text
  ACEPLEIADES
  ```

- `pngs_human_body_32x36/overlay/wielded/aunt_su_guns`, `pngs_normal_32x32/items/aunt_su_guns`, `pngs_small_20x20/items/aunt_su_guns`

  ```text
  By Aunt Su, edited by acepleiades
  ```

- `pngs_human_body_32x36/overlay/wielded/bag_garbage`, `pngs_normal_32x32/items/bag_garbage`

  ```text
  Sinister
  ```

- `pngs_human_body_32x36/overlay/wielded/brazier`, `pngs_incomplete_32x32/furniture/f_brazier`

  ```text
  int-ua/Fris0uman
  ```

- `pngs_human_body_32x36/overlay/wielded/by_AliK`, `pngs_normal_32x32/items/by_AliK`, `pngs_small_20x20/items/by_AliK`

  ```text
  by AliK
  ```

- `pngs_human_body_32x36/overlay/wielded/fishing_tools`, `pngs_tall_32x64/overlay/wielded/fishing_tools`

  ```text
  wielded fishing tools by ACEPLEIADES
  ```

- `pngs_human_body_32x36/overlay/wielded/mrasbestos`, `pngs_small_20x20/items/mrasbestos`

  ```text
  MrAsbestos

  cellphone edited by acepleiades
  ```

- `pngs_human_body_32x36/overlay/wielded/shark_plushie`, `pngs_normal_32x32/items/shark_plushie`, `pngs_small_20x20/items/magic_8_ball`, `pngs_small_20x20/items/teddy_bear`

  ```text
  Crudbone
  ```

- `pngs_human_body_32x36/overlay/wielded/wielded_primitive_adze`, `pngs_incomplete_32x32/vehicle/pallet_lifter`, `pngs_small_20x20/items/primitive_adze`

  ```text
  Sadenar
  ```

- `pngs_human_body_32x36/overlay/worn/beads_worn`

  ```text
  chronchitis and Kashou
  ```

- `pngs_human_body_32x36/overlay/worn/bodysuits`

  ```text
  wolfsuit by Paprika
  ```

- `pngs_human_body_32x36/overlay/worn/golf bag/credit.txt`

  ```text
  Created by Maia modified by Entity-y
  ```

- `pngs_human_body_32x36/overlay/worn/mrasbestos`, `pngs_normal_32x32/items/mrasbestos`

  ```text
  MrAsbestos
  ```

- `pngs_human_body_32x36/overlay/worn/robofac_enviro_suit_casual`

  ```text
  Aerin-of-the-Toast
  ```

- `pngs_human_body_plus_32x48/furniture/f_counter_gate_o`

  ```text
  Made by hoasd1 by editing f_counter_edge_ew.png
  ```

- `pngs_human_body_plus_32x48/mods/aftershock/monsters/mon_copbot`

  ```text
  model and render by int_ua, edits by ACEPLEIADES
  ```

- `pngs_human_body_plus_32x48/monsters/ferals/feral_humans_by_Luizi`, `pngs_small_20x20/items/butchery`

  ```text
  Luizi
  ```

- `pngs_human_body_plus_32x48/monsters/mon_beekeeper_fungal`, `pngs_human_body_plus_32x48/monsters/mon_zombie_fat_fungus`, `pngs_human_body_plus_32x48/monsters/mon_zombie_fungus_acidic`, `pngs_human_body_plus_32x48/monsters/mon_zombie_runner_fungal`, `pngs_human_body_plus_32x48/monsters/mon_zombie_tough_fungal`, `pngs_large_64x64/monsters/mon_wasp_fungus`, `pngs_large_64x64/monsters/mon_wasp_guard_fungus`, `pngs_large_64x64/monsters/mon_wasp_mega_fungus`, `pngs_large_64x64/monsters/mon_zeer_fungus`, `pngs_large_64x64/monsters/mon_zoose_fungus`, `pngs_normal_32x32/monsters/mon_fungal_raptor`, `pngs_normal_32x32/monsters/mon_wasp_small_fungus`, `pngs_normal_32x32/monsters/mon_wasp_small_guard_fungus`, `pngs_normal_32x32/monsters/mon_zombie_crawler_fungal`, `pngs_normal_32x32/monsters/mon_zombie_dog_fungus`, `pngs_small_20x20/items/plant_sac`, `pngs_small_20x20/items/veggy_tainted`, `pngs_tall_32x64/monsters/mon_fungaloid_shambler`

  ```text
  ShnitzelX2
  ```

- `pngs_human_body_plus_32x48/monsters/mon_hunting_horror`

  ```text
  fede
  ```

- `pngs_human_body_plus_32x48/monsters/mon_zombie_mancroc`

  ```text
  zombie snapper by LovamkicsiGazsi
  ```

- `pngs_human_body_plus_32x48/monsters/mon_zombie_rust`

  ```text
  Maia
  ```

- `pngs_human_body_plus_32x48/vehicle/solar`, `pngs_incomplete_32x32/fields/spotlight`, `pngs_incomplete_32x32/items/autoclave`, `pngs_incomplete_32x32/items/materials`, `pngs_incomplete_32x32/items/powders`, `pngs_incomplete_32x32/other/infrared_creature`, `pngs_normal_32x32/items/artifacts`, `pngs_normal_32x32/items/clay_things`, `pngs_normal_32x32/items/hydrogen_tank`, `pngs_normal_32x32/monsters/skitterbot`, `pngs_normal_32x32/other/unknown`, `pngs_normal_32x32/terrain/t_slime`, `pngs_small_20x20/items/basket_laundry`

  ```text
  int_ua
  ```

- `pngs_incomplete_32x32/furniture/f_camp_chair`

  ```text
  https://sketchfab.com/3d-models/exterior-chair-2p-e45e3b112dca4b9c896bb7034f05c625
  model by charles.cla
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/furniture/f_lane`

  ```text
  model and render by int_ua
  ```

- `pngs_incomplete_32x32/furniture/f_piano`

  ```text
  https://sketchfab.com/3d-models/upright-piano-ae0529d9da834820b8a9c30ec0b6228f#download
  model by Glowbox Designs
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/furniture/f_pinball_machine/credit.txt`

  ```text
  https://sketchfab.com/3d-models/pinball-machine-4e14ebb2feb04cce8f47742cb77c14cd
  model by higan69
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/furniture/f_seat_airplane`

  ```text
  https://sketchfab.com/3d-models/plane-seat-a4b5b9692a904dee8236a1e7e79f80fc
  model by icenvain
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/furniture/f_solar_unit`, `pngs_normal_32x32/items/solar`

  ```text
  https://sketchfab.com/3d-models/solar-panel-ff765abe2d324c91899541b43cc40c72
  model by Fabian van Dorst
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/furniture/f_speaker_cabinet`

  ```text
  https://sketchfab.com/3d-models/vintage-stereo-hi-fi-stack-w-speakers-31f5862ac47b436f8db70f8aa47d2b07
  model by Glowbox Designs
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/furniture/f_water_mill`

  ```text
  https://sketchfab.com/3d-models/simple-water-wheel-7d8afcc382854cf39c579602a6f46d77
  model by zero334
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/furniture/f_water_purifier/credit.txt`

  ```text
  https://sketchfab.com/3d-models/water-tank-a221c6525dc24dd89cf86a2967d65148
  model by Francesco Coldesina
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/30gal_barrel`

  ```text
  https://www.blendswap.com/blend/20571
  model by Duion
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/alarmclock`

  ```text
  https://sketchfab.com/3d-models/30days3d-day-2-bedroom-item-c8f10fc275894e088e451453a2cab667
  model by Jens
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/anickel`, `pngs_normal_32x32/items/by_ANickel`, `pngs_small_20x20/items/anickel`, `pngs_small_20x20/items/tanks`

  ```text
  ANickel
  ```

- `pngs_incomplete_32x32/items/bag_canvas_small`

  ```text
  https://sketchfab.com/3d-models/sack-v2-74f60f70effb486faf645519b3dae1a9
  model by TheDrone
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/bead_necklace`

  ```text
  beaded necklace item sprite by Kashou and chronchitis
  ```

- `pngs_incomplete_32x32/items/bucket`

  ```text
  https://sketchfab.com/3d-models/metal-bucket-ca65bbda65534f3fb077951beee8ed3a
  model by Cihan Gurbuz
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/camera_pro`

  ```text
  https://sketchfab.com/3d-models/dslr-camera-4b0f32666d1c4fabbb26aa3ced6b36f4
  model by John Dinwiddie
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/crops_norgeot`

  ```text
  https://sketchfab.com/3d-models/lowpoly-fruits-vegetables-d3be8fed96eb48be88b47bbe8d2951e1
  model by Loïc Norgeot
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/crops_norgeot/README.txt`

  ```text
  This folder was originally used for grouping all fruits and vegetables from one source model.
  ```

- `pngs_incomplete_32x32/items/extinguisher`

  ```text
  extinguisher.png
  https://sketchfab.com/3d-models/fire-extinguisher-5676b179b3b744c0aaae53a3dcea2300
  model by Loïc
  rendered by int_ua

  sm_extinguisher.png
  https://sketchfab.com/3d-models/fire-extinguisher-f4e8af4ef963412aa90ee390bfa465f0
  model by samt2510
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/fan`

  ```text
  https://sketchfab.com/3d-models/fan-animation-1757576875664d9ab891168a4c01b521
  model by 3DHaupt
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/holy_symbol`, `pngs_incomplete_32x32/items/plunger`, `pngs_incomplete_32x32/terrain/graffiti`, `pngs_incomplete_32x32/traps/tr_firewood_source`

  ```text
  skbzk
  ```

- `pngs_incomplete_32x32/items/jerrycan_big`

  ```text
  https://sketchfab.com/3d-models/jerrycan-a2c502a2eb60487e9faf4a87e19b57f3
  model by 3DMaesen
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/knife_combat`

  ```text
  https://sketchfab.com/3d-models/m9-bayonet-knife-eb61a59f65e449d2a2eabbaef76a4a43
  model by Michael Karel
  rendered by Some_stranger
  ```

- `pngs_incomplete_32x32/items/mask_gas`

  ```text
  https://sketchfab.com/3d-models/ncr-veteran-ranger-bobblehead-1b47d75b4e5a4548b5cb41aae45f8dcd
  model by cotman sam
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/pickaxe`

  ```text
  https://sketchfab.com/3d-models/pickaxe-5be1abb29e1d4389a68fc0005830c370
  model by darthkedar
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/pocketwatch`

  ```text
  https://sketchfab.com/3d-models/pocket-watch-dbb40c6f9226401f88230d46a12fa50f
  model by Artem Goyko
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/porkbelly`

  ```text
  DChieh
  ```

- `pngs_incomplete_32x32/items/radio`

  ```text
  https://www.blendswap.com/blend/23258
  model by chrisjpatty
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/warhammer`

  ```text
  https://sketchfab.com/3d-models/war-hammer-25aab91fbf8145059a01fb8863e49b46
  model by maximiliaanmaene
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/welding_mask`

  ```text
  https://sketchfab.com/3d-models/welding-mask-4f0462e1c43e4c1db947b8eb9d37b746
  model by guss67
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/wind_mill`, `pngs_tall_32x64/furniture/f_wind_mill`

  ```text
  https://sketchfab.com/3d-models/vintage-wind-turbine-gameasset-free-download-3e0ca3c6fdf14badbb5750220e6ca7ee
  model by DavidFalke
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/items/wooden_barrel`

  ```text
  rendered by Some_stranger
  ```

- `pngs_incomplete_32x32/items/zweihander`

  ```text
  https://sketchfab.com/3d-models/zweihander-683826bc40da4e7aba9a08a9db3aac30
  model by Nick Neissa
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/magiclysm/mon_leprechaun`, `pngs_large_64x64/magiclysm/monsters/mon_yulecat`, `pngs_normal_32x32/mods/magiclysm/mon_yulecat_cub`

  ```text
  DrEnzyme
  ```

- `pngs_incomplete_32x32/monsters/hacks`

  ```text
  grenade_hack.png
  mon_grenade_hack.png
  nuke_hack.png
  mon_nuke_hack.png
  https://sketchfab.com/3d-models/military-drone-2169104d64e64999b7ff3781451a8702
  model by osiris2000
  rendered by int_ua


  mon_manhack.png
  mon_gasbomb_hack.png
  mon_flashbang_hack.png
  mon_c4_hack.png
  mon_EMP_hack.png
  https://sketchfab.com/3d-models/drone-9afce7aa67d246f2b9f42ad2eecc2a29
  model by kalinarm
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/monsters/mon_grocerybot`

  ```text
  https://sketchfab.com/3d-models/robo-v1-e1d9dbd668b647a28f464cce9cb80657
  model by _SeF_
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/monsters/mon_weasel`

  ```text
  by Paprika
  ```

- `pngs_incomplete_32x32/terrain/desert_region/t_searth`

  ```text
  Enrymion
  ```

- `pngs_incomplete_32x32/terrain/electrical`

  ```text
  https://sketchfab.com/3d-models/electrical-box-free-383a234d6d80421fbe67080048cbbc70
  model by Mathieu Godard
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/terrain/t_fern`

  ```text
  https://www.blendswap.com/blend/23636
  model by BluePrintRandom
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/terrain/t_sandbox`

  ```text
  by hoasd1
  ```

- `pngs_incomplete_32x32/terrain/t_slot_machine/credit.txt`

  ```text
  https://sketchfab.com/3d-models/vintage-slot-machine-d8b3751f503d4b70ac7dc4a3e4b55bb2
  model by doomsentinel
  rendered by int_ua
  ```

- `pngs_incomplete_32x32/vehicle/boards/wood/WoodenHalfboards`, `pngs_normal_32x32/items/by_wynnter`, `pngs_normal_32x32/monsters/mon_shadow_snake`, `pngs_small_20x20/items/by_wynnter`, `pngs_small_20x20/items/from_msx/Wynnter`

  ```text
  Wynnter
  ```

- `pngs_incomplete_32x32/vehicle/external`

  ```text
  by Paprika:
  vp_tearer.png
  vp_ram_mattress.png
  vp_spike.png
  vp_ram_steel.png
  vp_ram_spiked.png
  ```

- `pngs_incomplete_giant_96x96/magiclysm/t_tree_burnt`, `pngs_incomplete_large_64x64/magiclysm/t_webbed_corpse`

  ```text
  By hoasd1 which made it by editing t_tree_elm_winter sprite
  ```

- `pngs_incomplete_large_64x64/monsters/mon_alpha_razorclaw`, `pngs_incomplete_large_64x64/monsters/mon_razorclaw`, `pngs_incomplete_large_64x64/no_hope/monsters/mon_chickenbot`

  ```text
  Dem Avalon
  ```

- `pngs_large_64x64/furniture/f_counter_gate_o`

  ```text
  Made by hoasd1 by editing f_counter_edge_ns.png
  ```

- `pngs_large_64x64/monsters/albino_penguin`

  ```text
  albino penguin by acepleiades
  ```

- `pngs_large_64x64/monsters/mon_antlion_giant`, `pngs_normal_32x32/monsters/mon_antlion_larva`

  ```text
  Calavera20012
  ```

- `pngs_large_64x64/monsters/mon_human_snail`

  ```text
  Human snail by Chronchitis and Feesp
  ```

- `pngs_large_64x64/monsters/mon_lady_bug_giant`

  ```text
  Paprika
  ```

- `pngs_large_64x64/monsters/mon_locust_mega`

  ```text
  By starpolemic
  ```

- `pngs_large_64x64/monsters/mon_mosquito_mega`

  ```text
  starpolemic
  ```

- `pngs_large_64x64/monsters/mon_science_bot`

  ```text
  Model by thetimelord https://www.blendswap.com/blend/19483
  render by int_ua
  ```

- `pngs_large_64x64/monsters/mon_wraith`

  ```text
  wraith by acepleiades and FUNNY INTERNET MAN (CHIEF)
  ```

- `pngs_large_64x64/monsters/nurse_bot`, `pngs_normal_32x32/items/forges`

  ```text
  model and render by int_ua, outline and edits by ACEPLEIADES
  ```

- `pngs_large_64x64/monsters/portal_storm`

  ```text
  mon_giant_appendage.png: composed and rendered by int_ua, used legs from https://www.blendswap.com/blend/22868
  ```

- `pngs_large_64x64/monsters/ugvs/mon_secubot_america`

  ```text
  Holli
  ```

- `pngs_large_64x64/terrain/t_improvised_shelter`, `pngs_large_64x64/terrain/t_improvised_shelter_filled`

  ```text
  design: sr_cwya
  art: hoasd1
  ```

- `pngs_normal_32x32/fields`

  ```text
  # fd_fire.png
  Material preset by Extrazhang https://blendswap.com/blend/27914
  Shape and render by int_ua
  ```

- `pngs_normal_32x32/fields/fd_acid`, `pngs_normal_32x32/fields/fd_bile`, `pngs_normal_32x32/fields/fd_congealed_light`, `pngs_normal_32x32/fields/fd_sludge`

  ```text
  vetal_l
  ```

- `pngs_normal_32x32/fields/fd_fire_int3/readme.txt.txt`

  ```text
  Actual sprites located at:

  ..\gfx\UltimateCataclysm\pngs_tall_32x64\fields\fd_fire_int3
  ```

- `pngs_normal_32x32/furniture/f_archery_target_box`, `pngs_small_20x20/items/archery_target_box`

  ```text
  hoasd1 by editing box_medium
  ```

- `pngs_normal_32x32/furniture/f_compact_ASRG_containment/credit.txt`

  ```text
  https://sketchfab.com/3d-models/electric-generator-e5343992c322442fa3f9fe9a5b301d4a
  model by pesawatkertas
  rendered by int_ua
  ```

- `pngs_normal_32x32/furniture/f_counter_gate_c`

  ```text
  Made by hoasd1 by editing f_counter_edge_ew.png and by editing f_counter_edge_ns.png
  ```

- `pngs_normal_32x32/furniture/f_freezer`

  ```text

  ```

- `pngs_normal_32x32/furniture/f_logstool`

  ```text
  hoasd1 by editing log sprite
  ```

- `pngs_normal_32x32/furniture/roof`

  ```text
  f_small_satelitte_dish.png
  f_TV_antenna.png
  f_cellphone_booster.png
  f_roof_turbine_vent.png
  f_vent_pipe.png
  Model and render by int_ua
  ```

- `pngs_normal_32x32/items/anvil`

  ```text
  https://www.blendswap.com/blend/20662
  model by AlanShukan
  rendered by int_ua
  ```

- `pngs_normal_32x32/items/armor_riot`, `pngs_small_20x20/items/hat_boonie`, `pngs_small_20x20/items/wasp_sting`, `pngs_small_20x20/items/xl_helmet_barbute`

  ```text
  sr_cwya
  ```

- `pngs_normal_32x32/items/containers`

  ```text
  30gal_drum
  https://sketchfab.com/3d-models/metal-drum-barrel-e2fe1f455599400fbb31b371dccb31e2
  model by Kyle Carpio
  rendered by int_ua

  55gal_drum by Wynter
  ```

- `pngs_normal_32x32/items/fish_bait`

  ```text
  fish bait by ACEPLEIADES
  ```

- `pngs_normal_32x32/items/fish_corpses`

  ```text
  fish corpses by ACEPLEIADES
  ```

- `pngs_normal_32x32/items/fish_trap`

  ```text
  plastic fish trap by ACEPLEIADES
  ```

- `pngs_normal_32x32/items/fishing_rod_basic`

  ```text
  basic fishing rod by ACEPLEIADES
  ```

- `pngs_normal_32x32/items/fishing_rod_professional`

  ```text
  pro fishing rod by ACEPLEIADES
  ```

- `pngs_normal_32x32/items/from_msx/garry`, `pngs_small_20x20/items/from_msx/garry`

  ```text
  garry
  ```

- `pngs_normal_32x32/items/gravel`, `pngs_small_20x20/items/bottle_bathroom`

  ```text
  fvck censorship
  ```

- `pngs_normal_32x32/items/hoboreel`

  ```text
  hobo hand fishing reel by ACEPLEIADES
  ```

- `pngs_normal_32x32/items/items_by_Rian_Quenlin`, `pngs_normal_32x32/monsters/mon_shifting_mass`

  ```text
  Rian Quenlin
  ```

- `pngs_normal_32x32/items/material_cement`, `pngs_small_20x20/items/battery`, `pngs_small_20x20/items/medical_tape`, `pngs_small_20x20/items/plant_fibre`, `pngs_small_20x20/items/pouch_autoclave`, `pngs_small_20x20/items/rx12_injector`, `pngs_small_20x20/items/sinew`

  ```text
  Chicken Delivery Man
  ```

- `pngs_normal_32x32/items/microwave`, `pngs_normal_32x32/terrain/t_adobe_brick_wall`, `pngs_normal_32x32/terrain/t_bridge`, `pngs_normal_32x32/terrain/t_grate`, `pngs_normal_32x32/terrain/t_privacy_fence`, `pngs_normal_32x32/terrain/t_sewage_pipe`, `pngs_small_20x20/items/bottle_twoliter`, `pngs_small_20x20/items/ceramic_shard`, `pngs_small_20x20/items/chain`, `pngs_small_20x20/items/inhaler`, `pngs_small_20x20/items/money_bundle`, `pngs_small_20x20/items/permanent_marker`, `pngs_small_20x20/items/survnote`, `pngs_small_20x20/items/talking_doll`

  ```text
  LovamkicsiGazsi
  ```

- `pngs_normal_32x32/monsters/Birds`, `pngs_small_20x20/items/plants_and_foods/nuts`

  ```text
  calavera20012
  ```

- `pngs_normal_32x32/monsters/firefly`

  ```text
  Shape by Solomonhn https://www.blendswap.com/blend/10755
  Updated materials and rendering by int_ua
  ```

- `pngs_normal_32x32/monsters/mon_aphid`

  ```text
  sosiggate
  ```

- `pngs_normal_32x32/monsters/rabbit`

  ```text
  sr_cwya (shape)
  int_ua (colors)
  ```

- `pngs_normal_32x32/other/sounds`

  ```text
  generic_sound.png
  based on ear image https://commons.wikimedia.org/w/index.php?curid=71052993 by ХЕРАЛДИКА СССС
  ```

- `pngs_normal_32x32/overmap/helipad`

  ```text
  by Essnato
  ```

- `pngs_normal_32x32/overmap/hunting_blind`

  ```text
  professional
  ```

- `pngs_normal_32x32/terrain/t_buffer_stop`

  ```text
  hoasd1
  Uses t_railroad_track_small_ns
  ```

- `pngs_normal_32x32/terrain/t_conveyor`

  ```text
  model and render by int_ua, outline and edits by Kashou
  ```

- `pngs_normal_32x32/terrain/t_deck_coating_no_roof`

  ```text
  made by hoasd1, but t_deck_coating_no_roof_y and other colors is made by editing the yellow dot of pavement_y
  ```

- `pngs_normal_32x32/terrain/t_door_bar`

  ```text
  hoasd1
  Uses edited t_bars
  ```

- `pngs_normal_32x32/terrain/t_fence_post`

  ```text
  by hoasd1 by editing t_fence_wire
  ```

- `pngs_normal_32x32/terrain/t_fence_rope`

  ```text
  hoads1
  ```

- `pngs_normal_32x32/terrain/t_lava`

  ```text
  Lava image by Andrea Stöckel https://www.publicdomainpictures.net/en/view-image.php?image=315947&picture=fire-flames-embers-lava
  Edited by Acepleiades
  ```

- `pngs_normal_32x32/terrain/t_mud`

  ```text
  acepleiades and hoasd1
  ```

- `pngs_normal_32x32/terrain/t_screened_porch_wall`

  ```text
  LovamkicsiGazsi and ACEPLEIADES
  ```

- `pngs_normal_32x32/terrain/t_ticket_machine`, `pngs_small_20x20/items/scraps_and_components/cardboard_roll`, `pngs_small_20x20/items/scraps_and_components/copper_rod`, `pngs_small_20x20/items/scraps_and_components/grinder_disks`, `pngs_tall_32x64/terrain/t_ticket_vendor`

  ```text
  Alias
  ```

- `pngs_normal_32x32/traps/by_AliK`

  ```text
  by AliK and vetal_l
  ```

- `pngs_normal_32x32/traps/tr_goo`

  ```text
  int_ua the bulletin board painter
  ```

- `pngs_normal_32x32/traps/tr_landmine`

  ```text
  by Noyb
  ```

- `pngs_normal_32x32/traps/tr_tripwire`

  ```text
  by Noyb and ACEPLEIADES
  ```

- `pngs_normal_32x32/vehicle/boat`

  ```text
  by Paprika:
  metal_boat_hull
  ```

- `pngs_normal_32x32/vehicle/vp_chargers`, `pngs_small_20x20/items/vp_chargers`

  ```text
  models and render by int_ua
  edits by acepleiades
  ```

- `pngs_small_20x20/items/acepleiades_unsorted/credits_candle.txt`

  ```text
  https://sketchfab.com/3d-models/candle-light-animated-d5e7042d18a14127a9971bb493b8c863
  model by CATENCODE
  rendered by int_ua
  ```

- `pngs_small_20x20/items/batteries`

  ```text
  batteries by ACEPLEIADES
  ```

- `pngs_small_20x20/items/bead_bracelet`

  ```text
  beaded bracelet item sprite by Kashou and chronchitis
  ```

- `pngs_small_20x20/items/bones`

  ```text
  bones by Noyb and ACEPLEIADES
  ```

- `pngs_small_20x20/items/bowl_pewter`, `pngs_small_20x20/items/thermometer`

  ```text
  CuteCottonCandyCat
  edits by acepleiades
  ```

- `pngs_small_20x20/items/by_int_ua`

  ```text
  microscope.png:
  Model by qubodup https://blendswap.com/blend/5703, recoloring, render and edits by int_ua
  ```

- `pngs_small_20x20/items/by_sr_cwya`

  ```text
  by sr_cwya
  ```

- `pngs_small_20x20/items/by_vetal_l`

  ```text
  by vetal_l
  ```

- `pngs_small_20x20/items/ceramic_cup`

  ```text
  https://sketchfab.com/3d-models/cup-f5627caad3c146f19cf21539db4da586
  model by PixelFX
  rendered by int_ua
  ```

- `pngs_small_20x20/items/cudgel`

  ```text
  Wrench In The Plan
  ```

- `pngs_small_20x20/items/earrings`, `pngs_small_20x20/items/rings`

  ```text
  by Chicken Delivery Man
  ```

- `pngs_small_20x20/items/flaregun`

  ```text
  https://sketchfab.com/3d-models/flare-gun-ca3695b7ecaf4e35a8b3f2e1ffb84c2c
  model by soidev
  rendered by int_ua
  ```

- `pngs_small_20x20/items/from_msx/Ryu`

  ```text
  Ryu
  ```

- `pngs_small_20x20/items/grenades`

  ```text
  MrAsbestos, vetal_l, acepleiades, fvck censorship
  ```

- `pngs_small_20x20/items/mp3`

  ```text
  mp3 player by chronchitis
  ```

- `pngs_small_20x20/items/oil_lamp_clay`

  ```text
  0_Marcell
  ```

- `pngs_small_20x20/items/plants_and_foods/food_fillers_from_bluecarrot16`

  ```text
  Images derived from images by bluecarrot16 at https://opengameart.org/content/lpc-food
  Edited by int_ua to fit size and style better
  ```

- `pngs_small_20x20/items/protein_bar_evac`

  ```text
  ArtificialMaou
  ```

- `pngs_small_20x20/items/pur_tablets`

  ```text
  Marcell
  ```

- `pngs_small_20x20/items/towel`

  ```text
  towel by ACEPLEIADES
  ```

- `pngs_small_20x20/items/washing`

  ```text
  washboard by int_ua
  ```

- `pngs_tall_32x64/fields/fd_fire_int3/credits.txt.txt`

  ```text
  some assets taken from:
  https://opengameart.org/content/fire-fx-burning-fire-animation
  ```

- `pngs_tall_32x64/furniture/f_gas_pump`

  ```text
  https://sketchfab.com/3d-models/vintage-gas-pump-7c188bdd8a8d4b9c8f5f6652009bd18c
  model by raphi14
  rendered by int_ua
  ```

- `pngs_tall_32x64/furniture/f_vending`

  ```text
  https://sketchfab.com/3d-models/vending-machine-242eaa6efeb3457a96a5086039583966
  model by Adrian Crisandy
  rendered by int_ua
  edits by I-am-Erk
  ```

- `pngs_tall_32x64/furniture/street_lights`

  ```text
  Model and render by int_ua
  ```

- `pngs_tall_32x64/furniture/wind_turbine`

  ```text
  https://sketchfab.com/3d-models/vintage-wind-turbine-gameasset-free-download-3e0ca3c6fdf14badbb5750220e6ca7ee
  model by Shivansh Singh
  rendered by smileynet
  ```

- `pngs_tall_32x64/monsters/mon_dispatch`

  ```text
  Model by BGuerrero https://blendswap.com/blend/28467
  Recolor and rendering by int_ua
  ```

- `pngs_tall_32x64/monsters/mon_fungal_tendril`

  ```text
  FUNNY INTERNET MAN
  ```

- `pngs_tall_32x64/monsters/robofac`

  ```text
  Originally rendered by int_ua using a model sourced from https://www.blendswap.com/blend/28467, by BGuerrero
  Redrawn and cleaned up by Erk
  ```

- `pngs_tall_32x64/terrain/t_water_cube`

  ```text
  Rian Quenlin & ACEPLEIADES
  ```

- `pngs_tall_32x64/terrain/t_window_stained`

  ```text
  photo by oatsy40, CC BY 2.0 https://www.flickr.com/photos/68089229@N06/14597764532
  adapted and tinted by int_ua
  ```


### Record B: Ultica tileset.txt

**gfx/UltimateCataclysm/tileset.txt**  
As shipped with Cataclysm: Bright Nights 2026-11-27-0343 (the Dark Days Ahead builds ship the same text).

```text
#Ultimate Cataclysm

NAME: UltimateCataclysm
VIEW: UltiCa
JSON: tile_config.json
TILESET: tiles.png

#visit https://discord.gg/kAXNZuy to discuss and contribute to this community-driven tileset!
#Development ongoing constantly!
#Filler trees originally sourced from opengameart.org and drawn by Yar, edited by I-am-Erk
#Further tile credits can be found in at https://github.com/I-am-Erk/CDDA-Tilesets/tree/master/gfx/UltimateCataclysm in folders for individual tiles.
```


### Record C: Licence notices

**CDDA-Tilesets readme.md, section "Licensing" (excerpt)**  
<https://github.com/I-am-Erk/CDDA-Tilesets/blob/eab55f0e2e4686345e1fbc4b1ce8f2bb1b459bed/readme.md>

```md
## Licensing
Cataclysm:Dark Days Ahead and the Ultimate Cataclysm tileset is the result of contributions from volunteers under the Creative Commons Attribution ShareAlike 3.0 license. The code and content of the game is free to use, modify, and redistribute for any purpose whatsoever. See [Creative Commons](http://creativecommons.org/licenses/by-sa/3.0/) for details. Some code distributed with the project is not part of the project and is released under different software licenses, the files covered by different software licenses have their own license notices.
```


**CDDA-Tilesets LICENSE.txt (excerpt: the paragraph on the game's content)**  
<https://github.com/I-am-Erk/CDDA-Tilesets/blob/eab55f0e2e4686345e1fbc4b1ce8f2bb1b459bed/LICENSE.txt>

```text
Cataclysm is licensed under the Creative Commons Attribution-ShareAlike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 444 Castro Street, Suite 900, Mountain View, California, 94041, USA.
```


**Cataclysm-DDA LICENSE.txt (excerpt: the paragraphs on the game's content; the rest covers fonts, sounds and code libraries)**  
Cataclysm: Dark Days Ahead, build 2026-11-27-0834, commit db8edfa34ae3affbc668aea232f86bc38d31daca

```text
Cataclysm is licensed under the Creative Commons Attribution-ShareAlike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 444 Castro Street, Suite 900, Mountain View, California, 94041, USA.
```


**Cataclysm-BN LICENSE.txt (excerpt: the paragraphs on the game's content; the rest covers fonts, sounds and code libraries)**  
Cataclysm: Bright Nights, commit 9290411fe019a02ce663820cbeec94904f45513d

```text
Cataclysm is licensed under the Creative Commons Attribution-ShareAlike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 444 Castro Street, Suite 900, Mountain View, California, 94041, USA.

The mod Magical Nights is licensed under the Creative Commons Attribution-ShareAlike 4.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/4.0/ or send a letter to Creative Commons, 444 Castro Street, Suite 900, Mountain View, California, 94041, USA.
```


**Cataclysm-TLG LICENSE.txt (excerpt: the paragraphs on the game's content; the rest covers fonts, sounds and code libraries)**  
Cataclysm: The Last Generation, build 2026-11-27-2335, commit 7d43360e8fa103fc37f2212144c05bea8ff69bb8

```text
Cataclysm is licensed under the Creative Commons Attribution-ShareAlike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 444 Castro Street, Suite 900, Mountain View, California, 94041, USA.
```


**Cataclysm-AOL LICENSE.txt (excerpt: the paragraph on the game's content; the rest covers fonts and code libraries)**  
Cataclysm: Arsenic and Old Lace, build 2026-11-22-0010, commit e4148899bd9320f69d1ab74aad10ba9fc3757eb0

```text
Cataclysm is licensed under the Creative Commons Attribution-ShareAlike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 444 Castro Street, Suite 900, Mountain View, California, 94041, USA.
```


**Cataclysm-TISH LICENSE.txt (excerpt: the paragraph on the game's content; the rest covers fonts and code libraries)**  
Cataclysm: There Is Still Hope, build 2023-10-25-1757, commit b1cfdb2b7eb7df9597c17ee2b0fc5bff7be845d9

```text
Cataclysm is licensed under the Creative Commons Attribution-ShareAlike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 444 Castro Street, Suite 900, Mountain View, California, 94041, USA.
```


**Cataclysm-EOD LICENSE.txt (excerpt: the paragraph on the game's content; the rest covers fonts and code libraries)**  
Cataclysm: Era Of Decay, build 2024-02-05-0550, commit 97a5480a5ade53c03284bc1f6eb4f205cfdd412e

```text
Cataclysm is licensed under the Creative Commons Attribution-ShareAlike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 444 Castro Street, Suite 900, Mountain View, California, 94041, USA.
```


### Record D: Bright Nights mods

From Cataclysm: Bright Nights, commit `9290411fe019a02ce663820cbeec94904f45513d`, `data/mods/`. Bright Nights' licence notice is in Record C. The Tankmod sprites (`data/json/external_tileset/Tankmod/`) come with no record of their own.

**Arcana_BN/documentation/LICENSE.txt**  


```text
Arcana is licensed under the Creative Commons Attribution-ShareAlike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 444 Castro Street, Suite 900, Mountain View, California, 94041, USA.
```


**Arcana_BN/modinfo.json**  


```json
[
  {
    "type": "MOD_INFO",
    "id": "Arcana",
    "name": "<color_cyan>Arcana and Magic Items</color>",
    "authors": [ "Chaosvolt" ],
    "description": "Adds a host of craftable magic items and spells, centered around the use of Arcana skill to research and exploit otherworldly monsters and anomalies.",
    "license": "CC-BY-SA-3.0",
    "version": "BN In-Repo Version, Update 4/28/2026",
    "category": "magical",
    "dependencies": [ "bn" ],
    "options_path": "options"
  }
]
```


**MMA/modinfo.json**  


```json
[
  {
    "type": "MOD_INFO",
    "id": "MMA",
    "name": "Mythical Martial Arts",
    "authors": [ "Photoloss" ],
    "maintainers": [ "Hymore246" ],
    "description": "A collection of fictional, mythologically inspired or otherwise unrealistic martial arts.",
    "category": "misc_additions",
    "dependencies": [ "bn" ]
  }
]
```


**CrazyCataclysm/modinfo.json**  


```json
[
  {
    "type": "MOD_INFO",
    "id": "crazy_cataclysm",
    "name": "Crazy Cataclysm",
    "authors": [ "Kevin" ],
    "description": "Want a little crazy in your Cataclysm?  Try this one.",
    "category": "misc_additions",
    "dependencies": [ "bn" ],
    "obsolete": false
  },
  {
    "type": "MONSTER_WHITELIST",
    "monsters": [
      "mon_zombie_dancer",
      "mon_zombie_jackson",
      "mon_shia",
      "mon_bear_smoky",
      "mon_zombie_skeltal",
      "mon_zombie_skeltal_minion"
    ]
  },
  {
    "type": "EXTERNAL_OPTION",
    "name": "CRAZY",
    "stype": "bool",
    "value": true
  }
]
```
