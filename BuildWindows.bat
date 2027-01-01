@echo off
rem Builds Bodega Beasts for Windows. Run this on a Windows PC, from the project folder.
rem Needs Unreal Engine 5.9 and Visual Studio 2022 with "Game development with C++".
setlocal
set "UE=C:\Program Files\Epic Games\UE_5.9"
if not "%~1"=="" set "UE=%~1"
if not exist "%UE%\Engine\Build\BatchFiles\RunUAT.bat" (
  echo Unreal Engine 5.9 was not found in "%UE%".
  echo Run this again with its folder, like:  BuildWindows.bat "D:\UE_5.9"
  pause
  exit /b 1
)
call "%UE%\Engine\Build\BatchFiles\RunUAT.bat" BuildCookRun -project="%~dp0bodegab.uproject" -target=BodegaBeasts -platform=Win64 -clientconfig=Shipping -build -cook -stage -pak -package -archive -archivedirectory="%~dp0Packages" -map=/Game/WildsparkPocket/Maps/L_Pocket -nop4 -utf8output -unattended -nodebuginfo -prereqs
if errorlevel 1 (echo The build failed. Scroll up for the first error.) else (echo Done. The game is in "%~dp0Packages\Windows".)
pause
