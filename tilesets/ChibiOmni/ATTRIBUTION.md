# Chibi Omni: attribution

Chibi Omni is an adaptation of other people's work. This file lists every source we know of,
what we took from it and what we changed. The upstream records themselves follow under
[Upstream records](#upstream-records), copied without changes to their wording.

None of the people or projects below made Chibi Omni or endorse it. The upstream credits name
the people who worked on those projects. Being named there does not mean someone took part in
Chibi Omni.

Licence: CC BY-SA 3.0, except where noted. One sprite is CC0 (source 4). See
[LICENSE.txt](LICENSE.txt).

## Sources

### 1. Chibi Ultica

- **What it is:** its own `tileset.txt` calls it "a combination of MSXotto+ tileset for monsters
  and characters, the Chibi part, and the Ultica tileset for the rest of the world"
  ([Record E](#record-e-chibi-ultica-tilesettxt-and-links)).
- **Artists:** Chibi Ultica keeps no credits of its own. Upstream, its sprite folders are links
  into MShockXotto+ (the `Chibi*` sheets and `dcss`) and Ultimate Cataclysm (the rest), so its
  artists are the ones credited under sources 2 and 3. The links are listed in Record E.
- **Where from:**
  - The sheets come from `gfx/ChibiUltica` in these game builds:
    - Cataclysm: Bright Nights 2026-11-27-0343,
      [commit 9290411](https://github.com/cataclysmbn/Cataclysm-BN/commit/9290411fe019a02ce663820cbeec94904f45513d),
      taken from its release zip. This is the main build.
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
  - The source repository is <https://github.com/I-am-Erk/CDDA-Tilesets>, folder `gfx/Chibi_Ultica`,
    at [commit eab55f0](https://github.com/I-am-Erk/CDDA-Tilesets/tree/eab55f0e2e4686345e1fbc4b1ce8f2bb1b459bed)
    (2026-11-25).
- **Licence:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), except the `dcss`
  sheet, which is CC0 (source 4).
- **Used in Chibi Omni:**
  - all base sheets: `Chibi*.png` and the Ultica sheets (`small.png`, `normal.png`, `tall.png`,
    `large.png`, `huge.png`, `giant.png`, `centered.png`, `human_body*.png`, `incomplete*.png`,
    `filler*.png`), plus `dcss.png`;
  - Chibi Ultica sprites copied onto `omni_*` and `omni_extra_*`.
- **What we changed:**
  - added entries that reuse Chibi Ultica sprites for things that look the same;
  - copied sprites from other game versions' Chibi Ultica onto our sheets, and filled in older
    versions from the Bright Nights copy;
  - made new sprites from them, as described under [Our own work](#our-own-work).

### 2. MShockXotto+ (MSXotto+): the "Chibi" monsters and characters

- **Artists:** the contributors to the CDDA-Tilesets project, and before them the MShock and Xotto
  tilesets.
  - All 399 per-sprite credit files: [Record F](#record-f-mshockxotto-per-sprite-credits).
  - The tileset's `tileset.txt`, and its `Credit.txt` ("List of previous contributors"):
    [Record G](#record-g-mshockxotto-tilesettxt-and-credittxt).
- **Ancestry:** MSXotto+'s `tileset.txt` says it "was imported from Cataclysm:Dark Days Ahead
  under Creative Commons Attribution-ShareAlike 3.0 Unported License", as of
  [CleverRaven/Cataclysm-DDA 60ff294](https://github.com/CleverRaven/Cataclysm-DDA/commits/60ff294b9613ae6cddcb250e84f7e66921e5f3ad/gfx/MshockXotto%2B),
  "see original for attribution details".
- **Where from:** <https://github.com/I-am-Erk/CDDA-Tilesets>, folder `gfx/MShockXotto+`, at commit
  eab55f0. Chibi Omni does not take MShockXotto+ directly; it takes MShockXotto+ sprites as they
  appear in Chibi Ultica (source 1).
- **Licence:** CC BY-SA 3.0.
- **Third-party material inside MSXotto+:** some upstream credits name outside sources. Examples:
  - Dungeon Crawl Stone Soup tiles;
  - raventale.itch.io's "Daily Doodles" pack;
  - Wikimedia Commons and fandom.com images, used as models for dinosaurs;
  - a fiverr commission.

  These notes are kept in Record F as written. Where they give no licence, we have not checked the
  terms of the outside material and do not claim any.
- **Used in Chibi Omni:** the `Chibi*.png` sheets, and the creatures and characters on `omni_*` and
  `omni_extra_*` made from them.

### 3. Ultica (Ultimate Cataclysm): the rest of the world

- **Artists:** the contributors to the CDDA-Tilesets project.
  - All 432 per-sprite credits files: [Record A](#record-a-ultica-per-sprite-credits).
  - Ultica's `tileset.txt`, which credits the filler trees to Yar, edited by I-am-Erk:
    [Record B](#record-b-ultica-tilesettxt).
- **Where from:** <https://github.com/I-am-Erk/CDDA-Tilesets>, folder `gfx/UltimateCataclysm`, at
  commit eab55f0. The sprites come from the game builds listed under source 1. Chibi Omni's world
  sprites are Ultica Omni's.
- **Licence:** CC BY-SA 3.0 ([Record C](#record-c-licence-notices)).
- **Third-party material inside Ultica:** some upstream credits name outside sources. Examples:
  - 3D models from sketchfab.com and blendswap.com;
  - a CC BY 2.0 photo by oatsy40;
  - OpenGameArt art;
  - Wikimedia Commons and publicdomainpictures.net images.

  These notes are kept in Record A as written.
- **Used in Chibi Omni:** the Ultica sheets that are part of Chibi Ultica, and the items, terrain,
  furniture and vehicle parts on `omni_*` and `omni_extra_*`, which are Ultica Omni's sprites.

### 4. Dungeon Crawl Stone Soup (CC0)

- **What we use:** `dcss.png` holds one sprite, `mirror_march_estoc`.
- **What the records say:**
  - Chibi Ultica's `tileset.txt`: "All sprites included in the dcss sheet come from Dungeon Crawl:
    Stone Soup and are under CC0 license. See https://github.com/crawl/tiles for more informations."
  - Its upstream credits (Record F, `pngs_dcss_32x32/mods/Xedra_Evolved/item/swords`) point to
    `rapier2.png` and `rapier3.png` in crawl/tiles.
- **Artists:** the Dungeon Crawl Stone Soup artists who released their tiles as CC0, listed in
  crawl/tiles' `ARTISTS.md` ([Record H](#record-h-dungeon-crawl-stone-soup)).
- **Where from:** <https://github.com/crawl/tiles> at
  [commit a6ea165](https://github.com/crawl/tiles/tree/a6ea1655db5c044829d9eea19a232fa6fcac87b0)
  (2020-09-04).
- **Licence:** [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **What we changed:** nothing. The sprite stays unchanged on its own sheet.

### 5. Mythical Martial Arts (Cataclysm: Bright Nights mod)

- **What we use:** `mod_MMA_0.png`, one sprite (`manual_mma_panzer`), copied unchanged from
  `data/mods/MMA/MMA_normal.png`. The mod marks its sprites for both Ultica and Chibi Ultica.
- **Where from:** Bright Nights
  [commit 9290411](https://github.com/cataclysmbn/Cataclysm-BN/commit/9290411fe019a02ce663820cbeec94904f45513d).
- **Mod author** (modinfo): Photoloss; maintainer Hymore246. **Who drew the sprite:** unresolved,
  as the mod does not record it.
- **Licence:** CC BY-SA 3.0 (Bright Nights' `LICENSE.txt`).
- **Records:** [Record D](#record-d-bright-nights-mods).

### 6. The games

We read the games' data to decide which sprite goes where. No game data is included, apart from
the tileset sheets listed above. The games' licence notices are in
[Record C](#record-c-licence-notices):

- Cataclysm: Dark Days Ahead, build 2026-11-27-0834.
- Cataclysm: Bright Nights, commit 9290411.
- Cataclysm: The Last Generation, build 2026-11-27-2335,
  [commit 7d43360](https://github.com/Cataclysm-TLG/Cataclysm-TLG/commit/7d43360e8fa103fc37f2212144c05bea8ff69bb8).
  It ships no Chibi Ultica, so Chibi Omni's entries for it reuse the Bright Nights copy.
- Cataclysm: Arsenic and Old Lace, build 2026-11-22-0010,
  [commit e414889](https://github.com/josihosi/Cataclysm-AOL/commit/e4148899bd9320f69d1ab74aad10ba9fc3757eb0).
- Cataclysm: There Is Still Hope, build 2023-10-25-1757,
  [commit b1cfdb2](https://github.com/Cataclysm-TISH-team/Cataclysm-TISH/commit/b1cfdb2b7eb7df9597c17ee2b0fc5bff7be845d9).
- Cataclysm: Era Of Decay, build 2024-02-05-0550,
  [commit 97a5480](https://github.com/AtomicFox556/Cataclysm-EOD/commit/97a5480a5ade53c03284bc1f6eb4f205cfdd412e).

## Our own work

These are on the `omni_*` and `omni_extra_*` sheets. All of it is an adaptation of the sprites
above and is released under CC BY-SA 3.0. It falls into four groups.

- **AI-assisted creatures and robot wrecks** in the Chibi look, for the ones Chibi Ultica has no
  sprite for.
  - Made with an image model run locally: Z-Image Turbo in ComfyUI.
  - Each was started from a Chibi Ultica (MSXotto+) sprite of a similar creature where there was
    one, and otherwise from a text description based on the game's description.
  - Every one was picked by hand from several candidates.
- **World sprites from Ultica Omni:** items, terrain, furniture and vehicle parts. These are Ultica
  Omni's AI-assisted and edited Ultica sprites (see Ultica Omni's `ATTRIBUTION.md`).
  - A few may have been started from a Bright Nights mod sprite: Arcana and Magic Items, the core
    Tankmod sprites, or Crazy Cataclysm.
  - Who drew those mod sprites is unresolved. Their records are in Record D.
- **Edited sprites:** recoloured, combined or cropped by our build scripts. This includes mutation
  overlays, tinted and faded from Chibi Ultica's own.
- **Unchanged sprites** from the other game versions' Chibi Ultica.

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


### Record E: Chibi Ultica tileset.txt and links

**gfx/Chibi_Ultica/tileset.txt**  
From CDDA-Tilesets commit `eab55f0`; the games ship the same text.

```text
NAME: Chibi_Ultica
VIEW: Chibi_Ultica
JSON: tile_config.json
TILESET: tiles.png

# Chibi Ultica is a combination of MSXotto+ tileset for monsters and characters, the Chibi part, and the Ultica tileset for the rest of the world.
# Visit https://discord.gg/kAXNZuy to discuss and contribute to this community-driven tileset!
# Source of both tileset ( and more ) can be found there: https://github.com/I-am-Erk/CDDA-Tilesets/tree/master/gfx

# All sprites included in the dcss sheet come from Dungeon Crawl: Stone Soup and are under CC0 license. See https://github.com/crawl/tiles for more informations.
```


**Links in upstream `gfx/Chibi_Ultica`** (symbolic links at commit `eab55f0`, listed by us). Chibi Ultica has no credits files of its own: its sprite folders are these links, so its credits are those in Record F (MShockXotto+) and Record A (Ultimate Cataclysm).

```text
layering.json -> ../UltimateCataclysm/layering.json
pngs_ChibiBig_80x64 -> ../MShockXotto+/pngs_big_80x64
pngs_ChibiHuge_128x128 -> ../MShockXotto+/pngs_huge_128x128
pngs_ChibiLarge_64x80 -> ../MShockXotto+/pngs_large_64x80
pngs_ChibiNormal_32x32 -> ../MShockXotto+/pngs_tiles_32x32
pngs_ChibiSmall_20x20 -> ../MShockXotto+/pngs_small_20x20
pngs_ChibiTall_32x48 -> ../MShockXotto+/pngs_tall_32x48
pngs_ChibiTaller_32x64 -> ../MShockXotto+/pngs_taller_32x64
pngs_ChibiWide_48x48 -> ../MShockXotto+/pngs_wide_48x48
pngs_centered_64x64 -> ../UltimateCataclysm/pngs_centered_64x64
pngs_dcss_32x32 -> ../MShockXotto+/pngs_dcss_32x32
pngs_filler_32x32 -> ../UltimateCataclysm/pngs_filler_32x32
pngs_fillergiant_96x96 -> ../UltimateCataclysm/pngs_fillergiant_96x96
pngs_fillerhoder_32x32 -> ../UltimateCataclysm/pngs_fillerhoder_32x32
pngs_giant_96x96 -> ../UltimateCataclysm/pngs_giant_96x96
pngs_huge_64x96 -> ../UltimateCataclysm/pngs_huge_64x96
pngs_human_body_32x36 -> ../UltimateCataclysm/pngs_human_body_32x36
pngs_human_body_plus_32x48 -> ../UltimateCataclysm/pngs_human_body_plus_32x48
pngs_incomplete_32x32 -> ../UltimateCataclysm/pngs_incomplete_32x32
pngs_incomplete_large_64x64 -> ../UltimateCataclysm/pngs_incomplete_large_64x64
pngs_large_64x64 -> ../UltimateCataclysm/pngs_large_64x64
pngs_normal_32x32 -> ../UltimateCataclysm/pngs_normal_32x32
pngs_small_20x20 -> ../UltimateCataclysm/pngs_small_20x20
pngs_tall_32x64 -> ../UltimateCataclysm/pngs_tall_32x64
```

### Record F: MShockXotto+ per-sprite credits

From <https://github.com/I-am-Erk/CDDA-Tilesets>, commit `eab55f0e2e4686345e1fbc4b1ce8f2bb1b459bed`, folder `gfx/MShockXotto+`.

399 credit files, 84 different texts. Each text is listed once, under every folder of `gfx/MShockXotto+` it was found in (the file name is shown when it is not `credits.txt`).

- `autotiles/fd_acid`, `pngs_small_20x20/items/stapler`, `pngs_tiles_32x32/field/fd_acid`

  ```text
  vetal_l
  ```

- `pngs_big_80x64/mods/Xedra_evolved/monster/mon_xe_unicorn`, `pngs_overmap_32x32/dollarstore`, `pngs_small_20x20/items/alarmclock`, `pngs_small_20x20/items/aquamarine`, `pngs_small_20x20/items/bag_holding_1`, `pngs_small_20x20/items/bathroom_scale`, `pngs_small_20x20/items/battleship`, `pngs_small_20x20/items/blade`, `pngs_small_20x20/items/blade_scythe`, `pngs_small_20x20/items/boxcutter`, `pngs_small_20x20/items/cannonball_4lb`, `pngs_small_20x20/items/carrot`, `pngs_small_20x20/items/cat_ears`, `pngs_small_20x20/items/cattail_jelly`, `pngs_small_20x20/items/checkers`, `pngs_small_20x20/items/circsaw_blade`, `pngs_small_20x20/items/copper_locket`, `pngs_small_20x20/items/cotton_patchwork`, `pngs_small_20x20/items/donut_holes`, `pngs_small_20x20/items/emergency_lockpick`, `pngs_small_20x20/items/fish_bowl`, `pngs_small_20x20/items/fur`, `pngs_small_20x20/items/glasses_monocle`, `pngs_small_20x20/items/gold_locket`, `pngs_small_20x20/items/gold_ring`, `pngs_small_20x20/items/gunpowder`, `pngs_small_20x20/items/homemade_burrito`, `pngs_small_20x20/items/honey_ant`, `pngs_small_20x20/items/instant_coffee`, `pngs_small_20x20/items/javelin`, `pngs_small_20x20/items/knife_folding`, `pngs_small_20x20/items/lawn_dart`, `pngs_small_20x20/items/leather`, `pngs_small_20x20/items/leather_cat_tail`, `pngs_small_20x20/items/light_disposable_cell`, `pngs_small_20x20/items/lock`, `pngs_small_20x20/items/magic_8_ball`, `pngs_small_20x20/items/match`, `pngs_small_20x20/items/medical_tape`, `pngs_small_20x20/items/mintpatties`, `pngs_small_20x20/items/mirror`, `pngs_small_20x20/items/money`, `pngs_small_20x20/items/mushroom`, `pngs_small_20x20/items/old_key`, `pngs_small_20x20/items/paint_brush`, `pngs_small_20x20/items/paints/black_paint`, `pngs_small_20x20/items/pebble`, `pngs_small_20x20/items/pictionary`, `pngs_small_20x20/items/pills`, `pngs_small_20x20/items/plastic_bucket`, `pngs_small_20x20/items/primitive_axe`, `pngs_small_20x20/items/pumpkin_muffins`, `pngs_small_20x20/items/pur_tablets`, `pngs_small_20x20/items/radio_car_wheel`, `pngs_small_20x20/items/sapphire`, `pngs_small_20x20/items/shrapnel`, `pngs_small_20x20/items/smart_lamp`, `pngs_small_20x20/items/tie_bow`, `pngs_small_20x20/items/toastem`, `pngs_small_20x20/items/toaster`, `pngs_small_20x20/items/umbrella`, `pngs_small_20x20/items/waterskin`, `pngs_small_20x20/mods/Magiclysm/items/dragon_black_scale`, `pngs_tiles_32x32/furniture/f_barstool`, `pngs_tiles_32x32/furniture/f_firefly_terrarium`, `pngs_tiles_32x32/furniture/f_floor_mattress`, `pngs_tiles_32x32/furniture/f_freezer`, `pngs_tiles_32x32/furniture/f_gazing_ball`, `pngs_tiles_32x32/furniture/f_glowingbulb`, `pngs_tiles_32x32/item/barstool`, `pngs_tiles_32x32/item/broadsword`, `pngs_tiles_32x32/item/cards_magic`, `pngs_tiles_32x32/item/freezer`, `pngs_tiles_32x32/item/hand_pump`, `pngs_tiles_32x32/item/inflatable_dragon`, `pngs_tiles_32x32/item/legrig`, `pngs_tiles_32x32/item/oxygen_tank`, `pngs_tiles_32x32/item/Rake`, `pngs_tiles_32x32/item/spear_homemade_halfpike`, `pngs_tiles_32x32/mods/Magiclysm/item/black_dragon_tanned_hide`, `pngs_wide_48x48/mods/Xedra_evolved/monster/mon_xe_unicorn_foal`, `pngs_wide_48x48/monsters/mon_halloween_dragon`

  ```text
  Ryu
  ```

- `pngs_dcss_32x32/mods/Xedra_Evolved/item/swords`

  ```text
  chamons
  https://github.com/crawl/tiles/blob/master/releases/Nov-2015/item/weapon/rapier3.png
  https://github.com/crawl/tiles/blob/master/releases/Nov-2015/item/weapon/rapier2.png
  ```

- `pngs_dcss_32x32/mods/Xedra_Evolved/monster/aspirants`

  ```text
  chamons
  https://github.com/crawl/tiles/blob/master/releases/Nov-2015/UNUSED/monsters/deep_dwarf_death_knight.png
  ```

- `pngs_dcss_32x32/mods/Xedra_Evolved/monster/marchlord`

  ```text
  chamons
  https://github.com/crawl/tiles/blob/master/releases/Nov-2015/UNUSED/monsters/wight_king.png
  ```

- `pngs_dcssTall_32x48/mods/xedra_evolved/monster/redcap_aspirant`

  ```text
  chamons
  https://github.com/crawl/tiles/blob/master/releases/Nov-2015/UNUSED/emissaries/trog.png
  ```

- `pngs_fillerlarge_64x64/monster/ashen_brawler`, `pngs_fillernormal_32x32/monster/oversized_crow`, `pngs_tall_32x48/monster/mon_crows_m240`, `pngs_tall_32x48/monster/mon_turret`, `pngs_tall_32x48/monster/mon_turret_rifle`, `pngs_taller_32x64/terrain/overhead_lights`, `pngs_tiles_32x32/monster/mon_turret_riot`, `pngs_wide_48x48/monsters/mon_turret_bmg`, `pngs_wide_48x48/monsters/Talon_ugv`

  ```text
  Acepleiades
  ```

- `pngs_fillerlarge_64x64/monster/exodii`, `pngs_fillertall_32x64/monster/exodii`, `pngs_tiles_32x32/spell/explosion_AEA_ATTENTION`

  ```text
  I-am-Erk
  ```

- `pngs_fillernormal_32x32/monster/cats`

  ```text
  wapcaplet
  ```

- `pngs_fillersmall_20x20/item/ultica_item/plants_and_foods/acepleiades`

  ```text
  acepleiades
  ```

- `pngs_fillertall_32x64/monster/aberations`

  ```text
  bombasticSlacks
  ```

- `pngs_huge_128x128/mods/Afterschock/monster/mon_tankbot`

  ```text
  Xotto
  ```

- `pngs_huge_128x128/mods/DinoMod/monster/mon_apatosaurus`

  ```text
  Modeled from https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/Apatosaurus_louisae_by_durbed.jpg/320px-Apatosaurus_louisae_by_durbed.jpg by Durbed
  ```

- `pngs_huge_128x128/mods/DinoMod/monster/mon_spinosaurus`

  ```text
  mon_spinosaurus modeled after:
  https://fr.wikipedia.org/wiki/Spinosaurus#/media/Fichier:Spinosaurus_aegyptiacus.png
  by Gustavo Monroy-Becerril 
  ```

- `pngs_huge_128x128/mods/DinoMod/monster/mon_tyrannosaurus`

  ```text
  Modeled from
  https://fr.vikidia.org/wiki/Tyrannosaurus_rex#/media/File:Tyrannosaurus_Rex_colored.png
  by myfavoritedinosaur.com and LadyofHats 
  ```

- `pngs_huge_128x128/monster/mon_kraken_guard`, `pngs_huge_128x128/monster/mon_kraken_queen`, `pngs_large_64x80/monsters/mon_octupus_stalker`, `pngs_small_20x20/items/mask_skull`, `pngs_small_20x20/items/unitard`, `pngs_tall_32x48/mods/Magiclysm/monster/mon_forgeborn`, `pngs_tiles_32x32/character/overlay/worn/armor_lorica`, `pngs_tiles_32x32/character/overlay/worn/skull mask`, `pngs_tiles_32x32/character/overlay/worn/swimsuits`, `pngs_tiles_32x32/character/overlay/worn/unitard`, `pngs_tiles_32x32/item/armor_lorica`, `pngs_tiles_32x32/monster/mon_octupus_stalker_spawn`, `pngs_wide_48x48/mods/Magiclysm/corpse_mon_forgeborn`

  ```text
  Boru M
  ```

- `pngs_large_64x80/furniture/f_boulder_large`, `pngs_tiles_32x32/field/fd_fire_int1`, `pngs_tiles_32x32/furniture/boulders`

  ```text
  AlbertTheTerrible
  ```

- `pngs_large_64x80/mods/DinoMod/monsters/mon_ceratosaurus`

  ```text
  Modeled from
  https://animals.fandom.com/wiki/Ceratosaurus?file=Ceratosaurus-Dinosaur.jpg
  by Brandonjcruz https://animals.fandom.com/wiki/User:Brandonjcruz
  ```

- `pngs_large_64x80/mods/Magiclysm/monster/mon_claygolem`, `pngs_large_64x80/mods/Magiclysm/monster/mon_plasicgolem`, `pngs_tiles_32x32/furniture/f_speaker_cabinet`, `pngs_tiles_32x32/mods/Magiclysm/monster/goblins`

  ```text
  Fris0uman
  ```

- `pngs_large_64x80/mods/xedra_evolved/monsters/mon_dream_drainer_mosquito`

  ```text
  Modified from https://github.com/I-am-Erk/CDDA-Tilesets/tree/master/gfx/MShockXotto%2B/pngs_large_64x80/monsters/mon_mosquito_mega
  ```

- `pngs_large_64x80/monsters/corpses/corpse_mon_afs_headless_horror`, `pngs_large_64x80/monsters/mon_afs_headless_horror`, `pngs_large_64x80/monsters/mon_boomer_glutton`, `pngs_large_64x80/monsters/mon_dispatch`, `pngs_large_64x80/monsters/mon_dispatch_military`, `pngs_large_64x80/monsters/mon_flying_polyp`, `pngs_large_64x80/monsters/mon_frog_mother`, `pngs_large_64x80/monsters/mon_hulk_pupa`, `pngs_large_64x80/monsters/mon_lady_bug_giant`, `pngs_large_64x80/monsters/mon_mutant_antler`, `pngs_large_64x80/monsters/mon_zombie_nullfield`, `pngs_large_64x80/monsters/mon_zpig_brute`, `pngs_small_20x20/monsters/larvae`, `pngs_small_20x20/monsters/mon_aphid_small`, `pngs_small_20x20/monsters/mon_chicks`, `pngs_tall_32x48/monster/mon_brute_pupa`, `pngs_tall_32x48/monster/mon_mantis_giant`, `pngs_tall_32x48/monster/mon_spawn_raptor`, `pngs_tall_32x48/monster/mon_spawn_raptor_shady`, `pngs_tiles_32x32/item/wood_swords`, `pngs_tiles_32x32/monster/beavers`, `pngs_tiles_32x32/monster/corpse_mon_crow_mutant`, `pngs_tiles_32x32/monster/corpses/corpse_mon_brute_pupa`, `pngs_tiles_32x32/monster/corpses/corpse_mon_mantis_giant`, `pngs_tiles_32x32/monster/corpses/corpse_mon_spawn_raptor`, `pngs_tiles_32x32/monster/corpses/corpse_mon_spawn_raptor_electric`, `pngs_tiles_32x32/monster/corpses/corpse_mon_spawn_raptor_shady`, `pngs_tiles_32x32/monster/corpses/corpse_mon_zombie_nullfield`, `pngs_tiles_32x32/monster/coyote/mon_coyote_mutant_venom`, `pngs_tiles_32x32/monster/mon_aphid`, `pngs_tiles_32x32/monster/mon_cockatrice`, `pngs_tiles_32x32/monster/mon_dog_zombie_brute`, `pngs_tiles_32x32/monster/mon_fungaloid_shambler`, `pngs_tiles_32x32/monster/mon_fungaloid_young`, `pngs_tiles_32x32/monster/mon_lab_security_drone`, `pngs_tiles_32x32/monster/mon_mutant_alpha_boss`, `pngs_tiles_32x32/monster/mon_skeleton_medical`, `pngs_tiles_32x32/monster/mon_tadpole_grabber`, `pngs_tiles_32x32/monster/mon_zombie_crawler_pupa`, `pngs_tiles_32x32/monster/mon_zombie_dog_acidic`, `pngs_tiles_32x32/monster/mon_zombie_dog_brute_acidic`, `pngs_tiles_32x32/monster/mon_zombie_flamer`, `pngs_tiles_32x32/monster/mon_zombie_necro_boomer`, `pngs_tiles_32x32/monster/mon_zombie_pig_gas`, `pngs_tiles_32x32/monster/mon_zombie_pupa`, `pngs_tiles_32x32/monster/mon_zombie_pupa_shady`, `pngs_tiles_32x32/monster/mon_zombie_regenerating`, `pngs_tiles_32x32/monster/rust zombies`

  ```text
  Dandy
  ```

- `pngs_large_64x80/monsters/dinosaur_credit.txt`

  ```text
  Triceratops
  https://commons.wikimedia.org/wiki/Triceratops#/media/File:Triceratops0225c.jpg

  Stegosaurus
  https://commons.wikimedia.org/wiki/Stegosaurus#/media/File:Ba%C5%82t%C3%B3w_Park_Jurajski_001.jpg

  Ankylosaurus
  https://commons.wikimedia.org/wiki/Category:Ankylosaurus_life_restorations#/media/File:Ankylosaurus,_Wild_Adventures.JPG

  Allosaurus
  https://commons.wikimedia.org/wiki/Allosaurus#/media/File:Allosaurus_in_Baltow_20060916_1500_white_background.jpg

  Parasaurolophus
  https://commons.wikimedia.org/wiki/Category:Parasaurolophus_life_restorations#/media/File:Parasaurolophus,_Wild_Adventures.JPG

  Utahraptor
  https://commons.wikimedia.org/wiki/Category:Utahraptor_life_restorations#/media/File:Baltow_JuraPark_utahraptor_ostrommaysorum_01.jpg

  Convertion to pixel made by Kari
  ```

- `pngs_large_64x80/monsters/mon_locust_mega`, `pngs_large_64x80/monsters/mon_mosquito_mega`

  ```text
  starpolemic
  ```

- `pngs_large_64x80/overlay/worn/foodperson`, `pngs_overmap_32x32/open_air`, `pngs_overmap_32x32/overmap_remembered_vehicle`, `pngs_tall_32x48/furniture/f_fridge`, `pngs_tiles_32x32/character/overlay/worn/chestguard_hard`, `pngs_tiles_32x32/furniture/f_dresser`, `pngs_tiles_32x32/furniture/f_floor_lamp`, `pngs_tiles_32x32/item/foodperson_mask`, `pngs_tiles_32x32/monster/dogs`

  ```text
  Stopsignal
  ```

- `pngs_overmap_32x32/evac_shelter`, `pngs_overmap_32x32/refugee_center`, `pngs_overmap_32x32/shipwreck`, `pngs_small_20x20/items/bowls`, `pngs_small_20x20/items/UPS`, `pngs_tall_32x48/monster/mon_robofac_prototype`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_seat`, `pngs_tiles_32x32/item/gloves_fingerless`, `pngs_tiles_32x32/item/gloves_leather`, `pngs_tiles_32x32/item/gloves_liner`, `pngs_tiles_32x32/item/lab_equipment`, `pngs_tiles_32x32/item/MRE`, `pngs_tiles_32x32/item/rings`, `pngs_tiles_32x32/item/seat`, `pngs_tiles_32x32/item/winter_gloves_army`, `pngs_tiles_32x32/monster/mon_eyebot`, `pngs_tiles_32x32/monster/mon_goose_canadian`, `pngs_tiles_32x32/monster/mon_grouse`, `pngs_tiles_32x32/monster/mon_opossum`, `pngs_tiles_32x32/monster/mon_pheasant`, `pngs_tiles_32x32/monster/mon_yrax_trifacet/credits`, `pngs_tiles_32x32/vehicle/boards/wood/WoodenHalfboards`

  ```text
  Wynnter
  ```

- `pngs_overmap_32x32/Houses`

  ```text
  house_garage by Obey
  ```

- `pngs_overmap_32x32/mission_arrow`

  ```text
  KorGgenT
  ```

- `pngs_small_20x20/items/1st_aid`, `pngs_small_20x20/items/nuts`, `pngs_small_20x20/items/paintball`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_1st_aid`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_pickaxe`, `pngs_tiles_32x32/item/pickaxe`

  ```text
  bloke
  ```

- `pngs_small_20x20/items/1st_aid_box/credits`

  ```text
  Original by Fris0uman
  Edit by Wynnter
  ```

- `pngs_small_20x20/items/binoculars`, `pngs_small_20x20/items/caltrops`, `pngs_small_20x20/items/ear_plugs`, `pngs_small_20x20/items/elec_shears`, `pngs_small_20x20/items/extension_cable`, `pngs_small_20x20/items/fiddlehead_boiled`, `pngs_small_20x20/items/fiddlehead_raw`, `pngs_small_20x20/items/fiddlehead_sauteed`, `pngs_small_20x20/items/forged_shears`, `pngs_small_20x20/items/fruits`, `pngs_small_20x20/items/grenades`, `pngs_small_20x20/items/horse_tack`, `pngs_small_20x20/items/kevlar_shears`, `pngs_small_20x20/items/knives`, `pngs_small_20x20/items/long_extension_cable`, `pngs_small_20x20/items/lug_wrench`, `pngs_small_20x20/items/machetes`, `pngs_small_20x20/items/makeshift_knife`, `pngs_small_20x20/items/multitool`, `pngs_small_20x20/items/oil_lamp`, `pngs_small_20x20/items/shears`, `pngs_small_20x20/items/shocktonfa_off`, `pngs_small_20x20/items/shocktonfa_on`, `pngs_small_20x20/items/sickles`, `pngs_small_20x20/items/slug_garden`, `pngs_small_20x20/items/snail_garden`, `pngs_small_20x20/items/solder`, `pngs_small_20x20/items/teapots`, `pngs_small_20x20/items/tonfa`, `pngs_small_20x20/items/tonfa_wood`, `pngs_tiles_32x32/character/overlay/wielded/binoculars`, `pngs_tiles_32x32/character/overlay/wielded/caltrops`, `pngs_tiles_32x32/character/overlay/wielded/ear_plugs`, `pngs_tiles_32x32/character/overlay/wielded/multitool`, `pngs_tiles_32x32/character/overlay/wielded/oil_lamps`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_blackjack`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_extinguisher`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_fiddlehead_boiled`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_fiddlehead_raw`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_fiddlehead_sauteed`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_grenades`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_hoe`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_horse_tack`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_khopesh`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_lug_wrench`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_machete`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_makeshift_knife`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_scythe`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_shocktonfa_off`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_shocktonfa_on`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_sickle`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_sickle_stone`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_sm_extinguisher`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_tonfa`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_tonfa_wood`, `pngs_tiles_32x32/character/overlay/wielded/shears`, `pngs_tiles_32x32/character/overlay/wielded/snail_and_slug`, `pngs_tiles_32x32/character/overlay/wielded/solder_wire`, `pngs_tiles_32x32/character/overlay/wielded/wielded_entension_cables`, `pngs_tiles_32x32/character/overlay/wielded/wielded_fruits`, `pngs_tiles_32x32/character/overlay/wielded/wielded_knives`, `pngs_tiles_32x32/character/overlay/wielded/wielded_teapots`, `pngs_tiles_32x32/character/overlay/worn/binoculars`, `pngs_tiles_32x32/item/blackjack`, `pngs_tiles_32x32/item/extinguisher`, `pngs_tiles_32x32/item/hoe`, `pngs_tiles_32x32/item/khopesh`, `pngs_tiles_32x32/item/makeshift_scythe_war`, `pngs_tiles_32x32/item/scythes`, `pngs_tiles_32x32/terrain/fern`

  ```text
  oxnard
  ```

- `pngs_small_20x20/items/bio_blade_weapon`, `pngs_tall_32x48/overlay/mutation/overlay_mutation_LUPINE_EARS`, `pngs_tall_32x48/overlay/overlay_worn_helmet_army`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_bio_blade_weapon`, `pngs_tiles_32x32/character/overlay/worn/overlay_worn_modularvest`, `pngs_tiles_32x32/monster/military_zombies`

  ```text
  Aquamarine
  ```

- `pngs_small_20x20/items/books`

  ```text
  Ryu : ZSG
  ```

- `pngs_small_20x20/items/brush`

  ```text
  Ryu & Wynnter
  ```

- `pngs_small_20x20/items/butter`, `pngs_small_20x20/items/duct_tape`, `pngs_small_20x20/items/strawberries`

  ```text
  Original by Ryu
  Edit by Wynnter
  ```

- `pngs_small_20x20/items/charcoal`, `pngs_small_20x20/items/pens`, `pngs_small_20x20/items/soldering_iron`, `pngs_small_20x20/items/superglue`, `pngs_tiles_32x32/item/multi_cooker`, `pngs_tiles_32x32/item/pet_carrier`, `pngs_tiles_32x32/item/tire_iron`

  ```text
  garry
  ```

- `pngs_small_20x20/items/cordless_drill`, `pngs_small_20x20/items/sponge_cake`, `pngs_tall_32x48/monster/mon_zombie_fursuit`

  ```text
  Made by Ryu
  ```

- `pngs_small_20x20/items/jerrycan`, `pngs_small_20x20/items/storage_batteries_20x20`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_jerrycan_big`, `pngs_tiles_32x32/furniture/f_workbench`, `pngs_tiles_32x32/item/storage_batteries`, `pngs_tiles_32x32/item/workbench`

  ```text
  Thomek
  ```

- `pngs_small_20x20/items/microscope`

  ```text
  int_ua
  ```

- `pngs_small_20x20/items/powders`

  ```text
  powder_white - by Ryu
  powder_yellow_brown, powder_brown_light, powder_orange, powder_orange_red - by Karol1223
  ```

- `pngs_small_20x20/items/rolling_paper`

  ```text
  Chicken Delivery Man
  ```

- `pngs_small_20x20/items/wheel`

  ```text
  wheel and wheel_wood made by Ryu
  ```

- `pngs_small_20x20/items/wires`

  ```text
  Uses https://github.com/I-am-Erk/CDDA-Tilesets/blob/master/gfx/MShockXotto%2B/pngs_small_20x20/items/copper_wire.png
  ```

- `pngs_tall_32x48/mods/Magiclysm/furniture/f_magiclysm_translocator_gate`

  ```text
  AlbertTheTerrible and Fris0uman
  ```

- `pngs_tall_32x48/mods/Xedra_evolved/monster/mon_defender_wood`

  ```text
  The head portion came from https://github.com/I-am-Erk/CDDA-Tilesets/blob/master/gfx/MShockXotto%2B/pngs_tiles_32x32/monster/mon_deer.png
  ```

- `pngs_tall_32x48/overlay/effects/prone`, `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_spear_spike`

  ```text
  sr_cwya
  ```

- `pngs_tall_32x48/overlay/mutation/overlay_mutation_RABBIT_EARS`, `pngs_tiles_32x32/character/overlay/mutations/rabbit_mutations`

  ```text
  Frozen Tear
  ```

- `pngs_tall_32x48/terrain/t_grass_alien`, `pngs_tiles_32x32/furniture/f_console`, `pngs_tiles_32x32/terrain/t_radio_controls`

  ```text
  Edited from AlbertTheTerrible's Mushroom Dream tileset
  ```

- `pngs_tall_32x48/terrain/t_ladder_down`, `pngs_tall_32x48/terrain/t_ladder_up`, `pngs_tall_32x48/terrain/t_ladder_up_down`, `pngs_tall_32x48/terrain/t_rope_up`, `pngs_tall_32x48/terrain/t_stairs_down`, `pngs_tall_32x48/terrain/t_stairs_up`, `pngs_tall_32x48/terrain/t_wood_stairs_down`, `pngs_tall_32x48/terrain/t_wood_stairs_up`, `pngs_tiles_32x32/furniture/f_ladder`, `pngs_tiles_32x32/terrain/t_ramp_down`, `pngs_tiles_32x32/terrain/t_ramp_up`, `pngs_tiles_32x32/terrain/t_sidewalk_ramp_down`, `pngs_tiles_32x32/terrain/t_sidewalk_ramp_up`, `pngs_tiles_32x32/terrain/t_slope_down`, `pngs_tiles_32x32/terrain/t_slope_up`

  ```text
  arrow by AlbertTheTerrible
  ```

- `pngs_tall_32x48/vehicle/motorcycle/credit.txt`

  ```text
  Acepleiades: handle_motor
  ```

- `pngs_tiles_32x32/character/overlay/mutations/overlay_mutation_ARM_FEATHERS`, `pngs_tiles_32x32/character/overlay/worn/nomad_bodyglove`, `pngs_tiles_32x32/character/overlay/worn/overlay_worn_ballistic_vest_esapi`, `pngs_tiles_32x32/character/overlay/worn/overlay_worn_ballistic_vest_heavy`, `pngs_tiles_32x32/character/overlay/worn/overlay_worn_ballistic_vest_heavy_arms`, `pngs_tiles_32x32/character/overlay/worn/overlay_worn_ballistic_vest_heavy_legs`, `pngs_tiles_32x32/character/overlay/worn/overlay_worn_robofac_gear`, `pngs_tiles_32x32/character/overlay/worn/worn_turtlenecks`, `pngs_tiles_32x32/character/overlay/worn/xedra_enviro_suit`

  ```text
  Crow
  ```

- `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_sharpened_pipe`

  ```text
  overlay_wielded_sharpened_pipe made by Wrench In The Plan
  ```

- `pngs_tiles_32x32/character/overlay/wielded/overlay_wielded_teleumbrella`

  ```text
  overlay_wielded_teleumbrella made by Wrench In The Plan
  ```

- `pngs_tiles_32x32/character/overlay/worn/bikini`

  ```text
  Boru M
  - overlay_worn_bikini_top_var_maid_bikini_top
  - overlay_worn_bikini_bottom_var_maid_bikini_bottom
  - overlay_worn_bikini_top_short
  - overlay_worn_bikini_bottom_short
  ```

- `pngs_tiles_32x32/character/overlay/worn/maid_dress`

  ```text
  Made by Boru M
  ```

- `pngs_tiles_32x32/field/fd_fungal_haze`

  ```text
  Sprites modified from https://github.com/I-am-Erk/CDDA-Tilesets/tree/master/gfx/MShockXotto%2B/pngs_tiles_32x32/field/fd_dust by fris0uman
  ```

- `pngs_tiles_32x32/furniture/f_cardboard_box`

  ```text
  barsoosayque
  ```

- `pngs_tiles_32x32/furniture/f_curtain`

  ```text
  LohTek
  ```

- `pngs_tiles_32x32/furniture/f_oven`

  ```text
  f_gas_oven made by Stopsignal
  ```

- `pngs_tiles_32x32/item/ammunitions`

  ```text
  The sprites in this folder (unless specified otherwise) are modified from Ultica's
  ammunitions sprites at https://github.com/I-am-Erk/CDDA-Tilesets/tree/master/gfx/UltimateCataclysm/pngs_normal_32x32/items/ammunition
  ```

- `pngs_tiles_32x32/item/armor_mc_heavyplate`, `pngs_tiles_32x32/item/chainmail_vest`, `pngs_tiles_32x32/item/robe_wizard`

  ```text
  Liz Molnar
  https://raventale.itch.io/daily-doodles-pixelart-asset-pack
  ```

- `pngs_tiles_32x32/item/art_gloves`

  ```text
  Based on the gloves_leather sprite by Wynnter
  ```

- `pngs_tiles_32x32/item/aunt_su_guns`

  ```text
  By Aunt Su, edited by acepleiades
  ```

- `pngs_tiles_32x32/item/bath_toy`, `pngs_tiles_32x32/item/plushies/ferret_plushie`, `pngs_tiles_32x32/item/plushies/rabbit_plushie`

  ```text
  DChieh
  ```

- `pngs_tiles_32x32/item/bodypillows`

  ```text
  bodypillow_var_bodypillow_furry sprite by Ryu
  ```

- `pngs_tiles_32x32/item/chitin_piece`

  ```text
  Rian Quenlin
  ```

- `pngs_tiles_32x32/item/meat_fatty`

  ```text
  "author": dchieh222
  "sprites": [ "bacon_uncut", "meat_fatty_cooked", "porkbelly", "raw_cured_fatty_meat" ]
  ```

- `pngs_tiles_32x32/item/sharpened_pipe`

  ```text
  Made by Wrench In The Plan
  ```

- `pngs_tiles_32x32/item/weed`

  ```text
  Brijo, Gules
  ```

- `pngs_tiles_32x32/mods/Aftershock/terrain/t_deaddirt`, `pngs_tiles_32x32/terrain/t_door`

  ```text
  Edited from AlbertTheTerrible's work
  ```

- `pngs_tiles_32x32/mods/Magiclysm/item/rune_kelvinist_ice_adept_weapon`

  ```text
  Edited from https://github.com/crawl/tiles/blob/master/releases/Nov-2015/item/weapon/scimitar1.png
  ```

- `pngs_tiles_32x32/mods/Magiclysm/item/tentacle_whip`

  ```text
  Modified from https://github.com/crawl/tiles/blob/master/releases/Nov-2015/item/weapon/bullwhip.png
  ```

- `pngs_tiles_32x32/mods/Magiclysm/monster/orcs`

  ```text
  Edited from https://github.com/crawl/tiles/blob/master/releases/Nov-2015/mon/orc_warrior.png

  mon_zorc by Boru M
  ```

- `pngs_tiles_32x32/mods/xedra_evolved/character/wielded/weapon/dreamdross_club`, `pngs_tiles_32x32/mods/xedra_evolved/character/wielded/weapon/redcap_club`, `pngs_tiles_32x32/mods/xedra_evolved/items/weapon/dreamdross_club`, `pngs_tiles_32x32/mods/xedra_evolved/items/weapon/redcap_club`

  ```text
  modified from https://github.com/crawl/tiles/blob/master/releases/Nov-2015/item/weapon/club.png
  ```

- `pngs_tiles_32x32/mods/xedra_evolved/furniture/f_ozma_poppy`

  ```text
  modified from https://github.com/I-am-Erk/CDDA-Tilesets/blob/master/gfx/MShockXotto%2B/pngs_tiles_32x32/furniture/f_mutpoppy.png by Dandy-boy
  ```

- `pngs_tiles_32x32/monster/dogs/mon_dog_beagle`

  ```text
  mon_dog_beagle by Qxx
  ```

- `pngs_tiles_32x32/monster/dogs/mon_dog_dachshund`

  ```text
  mon_dog_dachshund by Qxx
  ```

- `pngs_tiles_32x32/monster/mon_fungaloid`

  ```text
  Dandy mon_fungaloid
  Fris0uman mon_fungaloid_1
  ```

- `pngs_tiles_32x32/monster/mon_kreck`

  ```text
  Paprika & Fris0uman
  ```

- `pngs_tiles_32x32/monster/mon_zombie_phase_skulker`

  ```text
  karolasikora
  https://www.fiverr.com/karolasikora/create-a-pixel-avatar-or-character-of-you?source=order_page_summary_gig_link_title&funnel=1309a8628f82994617afd174f60e94ed
  ```

- `pngs_tiles_32x32/terrain/t_alien_meadow_grass`

  ```text
  Grass sprites modified from https://github.com/I-am-Erk/CDDA-Tilesets/tree/master/gfx/MShockXotto%2B/pngs_tiles_32x32/terrain/t_grass by Dandy-boy
  ```

- `pngs_tiles_32x32/terrain/t_alien_meadow_grass_long`

  ```text
  long grass sprites modified from https://github.com/I-am-Erk/CDDA-Tilesets/tree/master/gfx/MShockXotto%2B/pngs_tiles_32x32/terrain/t_grass_long by barsoosayque
  ```

- `pngs_tiles_32x32/terrain/t_alien_meadow_grass_tall`

  ```text
  tall grass sprites modified from https://github.com/I-am-Erk/CDDA-Tilesets/tree/master/gfx/MShockXotto%2B/pngs_tiles_32x32/terrain/t_grass_tall by barsoosayque
  ```

- `pngs_tiles_32x32/vehicle/motorcycle/credit.txt`

  ```text
  Acepleiades: saddle_motor, wheel_motor_rear and wheel_motor
  ```

- `pngs_tiles_32x32/vehicle/wooden frames`

  ```text
  Original author for Ultica: chronchitis

  Recolored by Fris0uman for MSX
  ```


### Record G: MShockXotto+ tileset.txt and Credit.txt

**gfx/MShockXotto+/tileset.txt**  
As shipped with Cataclysm: Dark Days Ahead 2026-11-27-0834.

```text
#MSHOCKXOTTO+ TILESET

#Name of the tileset
NAME: MshockXottoplus

#Viewing (Option) name of the tileset
VIEW: MSXotto+

#JSON Path - Default of tile_config.json
JSON: tile_config.json

#Tileset Path - Default of tinytile.png
TILESET: tiles.png

#MSXotto+ was imported from Cataclysm:Dark Days Ahead under Creative Commons Attribution-ShareAlike 3.0 Unported License(http://creativecommons.org/licenses/by-sa/3.0/) 
#as of https://github.com/CleverRaven/Cataclysm-DDA/commits/60ff294b9613ae6cddcb250e84f7e66921e5f3ad/gfx/MshockXotto%2B, see original for attribution details.

#Visit https://discord.gg/kAXNZuy to discuss and contribute to this community-driven tileset!
#Development ongoing constantly!
#Find source github at https://github.com/I-am-Erk/CDDA-Tilesets/tree/master/gfx/MShockXotto%2B

# All sprites included in the dcss sheet come from Dungeon Crawl: Stone Soup and are under CC0 license. See https://github.com/crawl/tiles for more informations.
```


**gfx/MShockXotto+/Credit.txt**  
As shipped with Cataclysm: Dark Days Ahead 2026-09-19-2324.

```text
List of previous contributors:

Sir Hoder, Tsu's, Waldo, Coleen, Deon, Blockhead, Arex, Mshock, egomassive, Ragamer, ChunkofMeat,
Ruxe, Oakforce, Xotto, Chezzo, Arkenstone1, SomeDeadGuy, budg3
```


### Record H: Dungeon Crawl Stone Soup

From <https://github.com/crawl/tiles>, commit `a6ea1655db5c044829d9eea19a232fa6fcac87b0`. Its list of tiles excluded for unclear licensing (`TILES_UNDER_UNKNOWN_LICENSE.md`) is not copied; our one sprite is not among them.

**README.md**  


```md
Crawl Stone Soup (http://crawl.develz.org/wordpress/) has graphical tiles based upon rltiles (http://rltiles.sourceforge.net/) with many modifications/additions.

Many of those artist making these changes have signed off their copyright, returning these tiles to a license similar to "public domain", CC Zero (http://creativecommons.org/publicdomain/zero/1.0/).

In an effort to promote sharing of this wonderful resource, this project seeks to periodically package these tiles from Crawl Stone Soup's version control, and provide them in a format easily consumable by other projects.

While every care possible has been taken to separate those tiles released into CC Zero from those who have not or can not be contacted, if you happen to see a tile incorrectly included in this export, please contact the maintainer (chris dot hamons at gmail dot com).

These tiles could not have been created nor re-licensed without the great work of the Crawl Stone Soup developers/artists.

- [List](ARTISTS.md) of artists who have given approval
- [List](TILES_UNDER_UNKNOWN_LICENSE.md) of tiles that are not eligible for reuse due to unclear licensing
```


**ARTISTS.md**  


```md
The following is the list of artists that gave approval in 2010 for their artwork to be released under CC:0. It is asserted that this covers any new art submitted to Crawl. Please contact the maintainer (chris.hamons@gmail.com) if this is incorrect.

- Eino Keskitalo evktalo@users.sourceforge.net (evktalo)
- David Lawrence Ramsey dolorous@users.sourceforge.net (dolorous)
- Enne Walker enne.walker@gmail.com (ennewalker)
- Poor_Yurik
- Stefan O'Rear stefanor@cox.net
- Jude Brown bookofjude@users.sourceforge.net
- Ixtli cg@325i.org
- Robert Vollmert rvollmert@gmx.net
- abrahamwl abrahamwl@gmail.com
- dshaligram 
- Jesse Luehrs doy@tozt.net
- David Ploog dploog@users.sourceforge.net (dploog)
- Mitsuhiro Itakura
- coolio
- Denzi
- Adam Borowski kilobyte@angband.pl (castamir)
- Porkchop
- Johanna Ploog j-p-e-g@users.sourceforge.net (j-p-e-g)
- Jinhlk
- rsaarelm
- Totaku
- Purge
- LoginError
- zebez
- n78291 (Shayne?)
- Charles Otto ottochar@gmail.com (caotto)

The following artists have given explicit approval that past and future artwork submitted to crawl is under CC:0.
- ontoclasm yokomeshi@gmail.com
- Neil Moore neil@s-z.org (|amethyst)
- donblas/chamons chris.hamons@gmail.com
- CanOfWorms
- minmay
- gammafunk
- Grunt (sgrunt hypergrunt deathgrunt Steve Melenchuk - smelenchuk@gmail.com)
- curio.solus@gmail.com (Curio)
- Raphael Langella raphael.langella@gmail.com
- Brendan Hickey - brendan@bhickey.net
- Nicholas Feinberg - pleasingfung@gmail.com (PleasingFungus)
- shmuale (wheals Shmuale Mark - shm.mark@gmail.com)
- Edgar A. Bering IV - trizor@gmail.com
- Florian Diebold flodiebold@gmail.com
- dolphin
- cjo
- Brannock
- floatRand
- XuaXua
- Mu muuuuu@gmail.com
- Omndra
- co
- Baconkid
- Eronarn
- xnmojo
- fusentrap
- frogbotherer - therealchriswest@hotmail.com
- pubby pubby8@gmail.com
- Corin Buchanan-Howland corin@buchananhowland.net
- Raumkraut
- roctavian - sicsemperjohn@gmail.com
- Marbit
- theTower mwclaws@gmail.com
```
