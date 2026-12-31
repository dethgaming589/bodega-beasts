# Bodega Beasts

*Created by DethDatGamer AKA Jarron Person*

![Bodega Beasts](Docs/thumbnail.png)

An original top-down adventure with a 90s Baltimore-inspired look. Explore ten towns, catch and raise 256 Beastkins, win ten dojos, climb the pagoda, and take on the two gangs that want the valley to go quiet.

| | |
|---|---|
| ![Title screen](Docs/title.png) | ![Splash](Docs/splash.png) |
| ![City](Docs/city.png) | ![Battle](Docs/battle.png) |
| ![Dojo](Docs/dojo.png) | |

## Play

Get the game from the **Releases** page.

- **Linux:** run this to download, extract and install the game, then open it from your app menu. Needs a graphics card with Vulkan.

  ```
  gh api repos/dethgaming589/bodega-beasts/contents/install.sh -H "Accept: application/vnd.github.raw" | bash
  ```

  This uses the [GitHub CLI](https://cli.github.com), signed in to an account that can see this repo. To install by hand instead, extract `BodegaBeasts-Linux.tar.gz` and run `./BodegaBeasts.sh`. To remove the game, run `bash install.sh --uninstall`.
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

The game notices whether you are using a keyboard, a controller or touch, and its hints change to match. If it guesses wrong, choose the layout in **Tab > Buttons**. Phones show on-screen buttons, which hide while a controller is in use. Controller support has only been tested with simulated input so far.

## Build it yourself

1. Install Unreal Engine 5.9.
2. Open `MyProject4.uproject` and press **Play**. The game opens on `L_Pocket`.
3. For a Windows `.exe`, install Visual Studio 2022 with "Game development with C++", then run `BuildWindows.bat`.

The 2D game is in `Content/WildsparkPocket`. An earlier 3D game, Wildspark, is in `Content/Wildspark`; open `L_SparkMeadow` to play it.
