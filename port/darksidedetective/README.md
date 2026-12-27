# The Darkside Detective for PortMaster

The Darkside Detective (Spooky Doorway) on Unity's own 64-bit Android player, run natively on the handheld by
[portmaster-unity](https://github.com/wild1walker/portmaster-unity)'s `ua_host`. No Android system, no x86
emulation and no 32-bit libraries are used.

No game files come with this port: you provide your own copy, and the first launch builds the game from it.

**Unity's Android player is not included.** Before installing, build two small donor APKs from Unity's
official download with the included script: [`donor/README.md`](donor/README.md). Without them the setup stops with a message.

## What you need

- your Windows copy of the game, built with Unity 2019.4.18f1 (the Epic Games one this port was made with, version
  2.17.0.4323). The setup checks the Unity version
- a 64-bit (aarch64) handheld with OpenGL ES 3 and PortMaster: made for the Anbernic RG34XXSP and its relatives
  (RG35XX H / Plus / SP / 2024, RG40XX, RG CubeXX, RG28XX) on modified stock OS, muOS or Knulli; other 64-bit
  PortMaster systems with glibc 2.30 or newer should do
- about 2 GB free on the card besides the game (the finished game takes less)

## Installing

1. Copy the port into the card's ports folder, so that `The Darkside Detective.sh` and the folder
   `darksidedetective` are where your other ports are.
2. Copy the whole game folder, the one with `thedarksidedetective.exe`, `thedarksidedetective_Data` and
   `MonoBleedingEdge`, into `darksidedetective/gamedata/`. Copy it, do not move it: the setup uses it up.
3. Put the handheld on its charger and launch The Darkside Detective. The setup converts the game once. If it is
   interrupted, launch again: it continues where it stopped.

One change is made to the game's own code: `InControl.dll` is told that it runs on Android, not on Windows, so that
the sticks, the d-pad, Start and Select have the right numbers (`setup/patchscript`, step 3b).

Tested on an Anbernic RG34XXSP. Similar 64-bit PortMaster handhelds should work but have not been confirmed.

## Controls

The game's own controller support, laid out as on an Xbox pad (the button positions count, not the letters printed
on the handheld):

| Button | What it does |
| --- | --- |
| Left stick | move the cursor |
| Right stick | move the cursor slowly, for small targets (both sticks together: faster) |
| Bottom or right face button | examine, talk; hold to drag an inventory item |
| Left or top face button | cancel, skip dialogue |
| D-pad | choose a line of dialogue; left or right shows what can be clicked in a scene (on handhelds without sticks it moves the cursor too) |
| Start or Select | pause menu |

PortMaster's exit hotkey (Select + Start on most systems) quits.

## If something goes wrong

- `darksidedetective/patchlog.txt`: the setup's log
- `darksidedetective/log.txt`: the last run's log (`log.prev.txt`: the one before)
- `darksidedetective/port.env`: the game's options

Saves are in `darksidedetective/data/`.

## Thanks

Spooky Doorway for the game; wild1walker and the portmaster-unity contributors for the toolkit; Knifethrower for
the GRIS port, whose setup script this one is made from; the PortMaster team. Licences: `licenses/`.
