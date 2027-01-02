# Bodega Beasts

*Created by DethDatGamer AKA Jarron Person*

![Bodega Beasts](Docs/thumbnail.png)

**Catch the beat. Keep the valley loud.**

Bodega Beasts is an original top-down adventure with a 90s Baltimore-inspired look. Its creatures, characters, story, maps, art and music were all made for this game.

Nine years ago your father walked out of Springhollow. He left you a jacket, a little drum of a beast named Drumlo, and a note: do not let this valley go quiet. Now two gangs are buying up the streets and locking away the Beastkins who fill them with music. Style your hunter, build a team and find out why he left.

![Preview](Docs/preview.gif)

**[Meet all 257 Beastkins and see how they evolve](Docs/DEX.md)** (spoilers)

**Videos:** [Trailer (77 seconds)](Docs/videos/trailer.mp4) · [Catching a Beastkin and watching one evolve](Docs/videos/catching.mp4) · [Fusing and hatching](Docs/videos/cutscenes.mp4) · [A Hokage San battle](Docs/videos/battle.mp4) · [Road trip](Docs/videos/road-trip.mp4) · [Sailing](Docs/videos/sailing.mp4)

## Pictures

| | |
|---|---|
| ![Title screen](Docs/title.png) | ![Marrow opens the story on the morning radio](Docs/story.png) |
| ![Choosing a first partner](Docs/partner.png) | ![Riding a bike around Lanternport](Docs/city.png) |
| ![An autumn battle](Docs/autumn.png) | ![Fighting Zuri of the Hokage San](Docs/dojo_battle.png) |
| ![A boulder puzzle in a dojo](Docs/puzzle.png) | ![The magic shop](Docs/magic_shop.png) |
| ![Driving to the next town](Docs/driving.png) | ![Flying](Docs/flying.png) |
| ![Sailing](Docs/sailing.png) | ![Choosing a ride](Docs/rides.png) |
| ![Firing a spark to catch a Beastkin](Docs/catching.png) | ![Tapkit starting to evolve](Docs/evolving.png) |
| ![Two Beastkins fusing into one](Docs/fusing.png) | ![An egg hatching](Docs/hatching.png) |
| ![The Cozy Nest Daycare](Docs/daycare.png) | ![A locked gate in the Hokage San pagoda](Docs/pagoda.png) |
| ![Choosing your own keys](Docs/keys.png) | |

## What you can do

- **Catch and raise 257 Beastkins** across ten elements. Wear one down, then catch it with a spark or your weapon. They grow, evolve, and some pairs combine into something new. See them all in the [Beastkin dex](Docs/DEX.md).
- **Hatch eggs at the Cozy Nest Daycare** in Lanternport. Leave two Beastkins of one family there, or any Beastkin with a copycat Mimeo, and walk until an egg arrives.
- **Watch short cutscenes** when two Beastkins fuse and when an egg hatches. Press E to skip to the big moment.
- **Explore a connected world:** a valley, a harbor city, ten towns, wild roads, 15 caves and 20 ancient ruins with sliding-tile puzzles.
- **Win ten dojos,** each with a boulder puzzle before its leader, then climb the pagoda and face the Hokage San. Each floor's gate opens once you beat its challenger.
- **Fight beside your team** in dojos, the pagoda and boss battles, with 58 weapons, a book of spells and ten magic keepsakes. Every element has its own attack effects and sounds, and the attack menu can start on the attack you used last.
- **Follow a full story:** a prologue, 12 chapters and an epilogue, with two villain gangs, a hometown rival and a missing father.
- **Make it yours:** hairstyles, 90s outfits with dresses, skirts and heels, nicknames, menu colors, a home to buy in every town, and a bike, moped, car, boat and plane to paint. Twenty-four songs and eight music visualizers to choose from, and an upscaler in the pause menu that smooths the pixel art (computers only).
- **Sail and fly yourself:** steer your boat across the valley's waters or your plane over the map, or sit back and watch the trip.
- **Docks by the sea:** twelve towns have a pier. Walk to the end and set sail for the islands.
- **Items and Magic:** open them in the Holo cast to share food with your team and read up on every spell and keepsake.
- **Glowing puzzles:** floor jigsaws, boulder plates and ancient stones show what is in place and what still has to move.
- **Play Stoop Clash,** a turn-based card game against 20 neighbors: attach Sparks, evolve, attack, and knock out four Beastkins to win.
- **Watch the world change** with day and night, four seasons, and travel scenes by road, sea and air.
- **Listen:** twenty-four original hip-hop, R&B, pop and jazz tracks, eight of them just for battles, with a music player and a visualizer that follows the beat.

## Play

Get the game from the **Releases** page.

- **Linux:** run this to download, extract and install the game, then open it from your app menu. Needs a graphics card with Vulkan.

  ```
  curl -fsSL https://raw.githubusercontent.com/dethgaming589/bodega-beasts/main/install.sh | bash
  ```

  To install by hand instead, extract `BodegaBeasts-Linux.tar.gz` and run `./BodegaBeasts.sh`. To remove it, see [Remove the game](#remove-the-game).
- **Android:** install `BodegaBeasts-Android.apk` (Android 8 or newer, 64-bit). This is a test build that has not been tried on a real phone yet.
- **Windows:** no download yet. Build it with `BuildWindows.bat` (see below).

| Action | Keyboard | Xbox style | PlayStation style | Switch style |
|---|---|---|---|---|
| Move | WASD or arrows | Stick or D-pad | Stick or D-pad | Stick or D-pad |
| Run | Shift | RT | R2 | ZR |
| Talk, select, fire | E | A | Cross | B |
| Back | X | B | Circle | A |
| Menu | Tab | Menu | Options | + |
| Switch ride | R | Y | Triangle | X |

The game notices whether you are using a keyboard, a controller or touch, and its hints change to match. If it guesses wrong, choose the layout in **Tab > Buttons**. Phones show on-screen buttons, which hide while a controller is in use; tap **RUN** once to keep running and again to walk. Controller support has only been tested with simulated input so far.

To choose your own keyboard keys, open **Tab > Key binds** on a computer. **Usual keys** there puts them back.

On a phone you can also tap menu choices, moves and puzzle pieces directly. Lists where a slip could cost you, such as shops and the world map, need a second tap to confirm.

Every town has an item shop. The world map marks them, and tells you where to find the one in the town you pick.

There are three save slots. **New game** asks which one to use, and **Continue** lets you pick when you have more than one. **Remove saves** deletes one for good.

## Remove the game

**Linux:** close the game, then run:

```
curl -fsSL https://raw.githubusercontent.com/dethgaming589/bodega-beasts/main/install.sh | bash -s -- --uninstall
```

This removes the game, its app launcher entry and its icon. Your save is kept, so you can install again later and carry on.

To delete your save and settings too, run this afterwards. **It can't be undone.**

```
rm -rf ~/.config/Epic/BodegaBeasts
rm -f ~/.config/Epic/MyProject4/Saved/SaveGames/WildsparkPocket*.sav
```

The second line removes saves from versions before 1.6.1, which used a different folder. Version 1.6.1 copies them across the first time it starts.

If you extracted the game by hand, just delete the `BodegaBeasts` folder.

**Android:** hold the Bodega Beasts icon and choose **Uninstall**. This normally deletes your save too.

## Build it yourself

1. Install Unreal Engine 5.9.
2. Open `bodegab.uproject` and press **Play**. The game opens on `L_Pocket`.
3. For a Windows `.exe`, install Visual Studio 2022 with "Game development with C++", then run `BuildWindows.bat`.

The scripts that made the art, music, story and game logic are in [`Tools`](Tools/README.md).

The 2D game is in `Content/WildsparkPocket`. An earlier 3D game, Wildspark, is in `Content/Wildspark`; open `L_SparkMeadow` to play it.

The upscaler options use changed versions of AMD FidelityFX Super Resolution 1.0 and the NVIDIA Image Scaling SDK, both under the MIT license. See [THIRD_PARTY.txt](THIRD_PARTY.txt).
