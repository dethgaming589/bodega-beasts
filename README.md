# Bodega Beasts

*Created by DethDatGamer AKA Jarron Person*

![Title screen](Docs/title.png)

An original top-down adventure with a 90s Baltimore-inspired look. Explore ten towns, catch and raise 256 Beastkins, win ten dojos, climb the pagoda, and take on the two gangs that want the valley to go quiet.

| | |
|---|---|
| ![City](Docs/city.png) | ![Battle](Docs/battle.png) |
| ![Dojo](Docs/dojo.png) | ![Splash](Docs/splash.png) |

## Play

Get the game from the **Releases** page.

- **Linux:** extract `BodegaBeasts-Linux.tar.gz` and run `./BodegaBeasts.sh`. Needs a graphics card with Vulkan.
- **Android:** install `BodegaBeasts-Android.apk` (Android 8 or newer, 64-bit). This is a test build that has not been tried on a real phone yet.
- **Windows:** no download yet. Build it with `BuildWindows.bat` (see below).

| Key | Action |
|---|---|
| WASD or arrows | Move |
| Shift | Run |
| E | Talk, select, fire |
| X | Back |
| Tab | Menu |
| R | Switch ride |

Phones show on-screen buttons with the same names. Gamepad buttons are mapped too, but have not been tested.

## Build it yourself

1. Install Unreal Engine 5.9.
2. Open `MyProject4.uproject` and press **Play**. The game opens on `L_Pocket`.
3. For a Windows `.exe`, install Visual Studio 2022 with "Game development with C++", then run `BuildWindows.bat`.

The 2D game is in `Content/WildsparkPocket`. An earlier 3D game, Wildspark, is in `Content/Wildspark`; open `L_SparkMeadow` to play it.
