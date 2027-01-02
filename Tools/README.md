# Source code

Bodega Beasts is an original game. Its art, maps, music, sound effects and story are made by the scripts in this folder.

## Where the game logic is

The game runs on two Blueprints. Their full source is here as readable text:

| File | What it holds |
|---|---|
| `BodegaBeasts/BP_PocketPawn.dsl` | Game rules: walking, battles, catching, shops, story, saving |
| `BodegaBeasts/BP_PocketHUD.dsl` | Everything drawn on screen |
| `BodegaBeasts/pocket_dsl.py` | Writes both files above, plus the game's tables |
| `BodegaBeasts/pocket_story.py` | All story dialogue |

## What makes the rest

| Scripts | What they make |
|---|---|
| `pocket_dex.py`, `pocket_dex.cpp`, `pocket_sprites.cpp` | Beastkins, hunters, clothes and townspeople |
| `pocket_world.py`, `pocket_city.py`, `pocket_heights.py`, `pocket_towns.py`, `pocket_routes.py` | Outdoor maps, caves and ruins |
| `pocket_rooms.py`, `pocket_bodega.py`, `pocket_magic.py`, `pocket_villains.py`, `pocket_gates.py`, `pocket_setup_routes.py` | Rooms, shops, headquarters and the roads between towns |
| `pocket_seasons.py` | Seasons and night lights |
| `pocket_arms.py` | Weapons |
| `pocket_rides.cpp`, `pocket_voyage.cpp`, `pocket_trip.py`, `pocket_road.py` | Vehicles and the travel scenes |
| `pocket_paint.py`, `pocket_splash.py`, `pocket_thumb.py`, `pocket_padfont.py` | Story paintings, opening splash, thumbnail and button icons |
| `pocket_music.cpp` | Music and most sound effects |
| `pocket_load.py` | Loads finished art and logic into the open Unreal project |
| `make_dex.py` | The public [Beastkin dex](../Docs/DEX.md), from the game's own tables |
| `tests/` | Scripts that play the game with simulated key presses |

`Wildspark3D/` has the same kind of source for the earlier 3D game.

## Good to know

- You don't need any of this to play or build the game. The finished assets are in `Content/`.
- These are working scripts, not a one-click build. Some read pictures or tables written by others, and the intermediate pictures and sounds are not included.
- The scripts use Python 3 and `ffmpeg`. The C++ files build with `g++ -std=c++17 -O3 -fopenmp`.
- `pocket_load.py` and the tests run inside the Unreal Editor and expect the scripts in `Saved/WildsparkSource`.
- `pocket_splash.py` reads drawing code from Royal Rescue, a separate project by the same creator. Set `ROYAL_RESCUE_PY` to that file to run it.
