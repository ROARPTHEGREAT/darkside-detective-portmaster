#!/bin/bash

XDG_DATA_HOME=${XDG_DATA_HOME:-$HOME/.local/share}

if [ -d "/opt/system/Tools/PortMaster/" ]; then
  controlfolder="/opt/system/Tools/PortMaster"
elif [ -d "/opt/tools/PortMaster/" ]; then
  controlfolder="/opt/tools/PortMaster"
elif [ -d "$XDG_DATA_HOME/PortMaster/" ]; then
  controlfolder="$XDG_DATA_HOME/PortMaster"
else
  controlfolder="/roms/ports/PortMaster"
fi

source $controlfolder/control.txt
[ -f "${controlfolder}/mod_${CFW_NAME}.txt" ] && source "${controlfolder}/mod_${CFW_NAME}.txt"
get_controls

# The Darkside Detective on Unity's 64-bit Android player, with the game's own code on Unity's Mono for aarch64,
# run natively by portmaster-unity's ua_host. The first launch builds the game from your copy in
# ports/darksidedetective/gamedata/ (see README.md there).
GAMEDIR="/$directory/ports/darksidedetective"
cd "$GAMEDIR" || exit 1
mv -f "$GAMEDIR/log.txt" "$GAMEDIR/log.prev.txt" 2>/dev/null
> "$GAMEDIR/log.txt" && exec > >(tee "$GAMEDIR/log.txt") 2>&1
echo "The Darkside Detective: $CFW_NAME on $DEVICE_NAME ($DEVICE_ARCH), ${DISPLAY_WIDTH}x${DISPLAY_HEIGHT}, RAM $(awk '/MemTotal/{print int($2/1024)" MB"}' /proc/meminfo)"

if [ "$(uname -m)" != aarch64 ]; then
  pm_message "The Darkside Detective needs a 64-bit ARM (aarch64) system."
  sleep 8
  pm_finish
  exit 1
fi

# ---- first launch: build the game from your copy (PortMaster's patcher shows the progress)
if [ ! -f "$GAMEDIR/.setup_done" ]; then
  if [ -f "$GAMEDIR/setup/patchscript" ]; then
    export GAMEDIR DEVICE_ARCH controlfolder
    chmod +x "$GAMEDIR/setup/patchscript"
    if [ -f "$controlfolder/utils/patcher.txt" ]; then
      export PATCHER_FILE="$GAMEDIR/setup/patchscript"
      export PATCHER_GAME="The Darkside Detective"
      export PATCHER_TIME="up to an hour, once"
      source "$controlfolder/utils/patcher.txt"
    else      # (a PortMaster without its patcher: no progress screen)
      pm_message "The Darkside Detective is being set up. This takes up to an hour, once. Keep the handheld on its charger."
      "$GAMEDIR/setup/patchscript"
    fi
    cd "$GAMEDIR"   # the patcher runs in this shell and may leave another working directory
  fi
  if [ ! -f "$GAMEDIR/.setup_done" ]; then
    why=$(grep -a '^PATCH_FAIL_MSG:' "$GAMEDIR/patchlog.txt" 2>/dev/null | tail -1); why=${why#PATCH_FAIL_MSG:}
    pm_message "The Darkside Detective is not set up yet. ${why:-Copy your Windows game folder into ports/darksidedetective/gamedata and launch again.} (log: ports/darksidedetective/patchlog.txt)"
    sleep 10
    pm_finish
    exit 1
  fi
fi

# the built-in pad reaches the game as an Android gamepad
export SDL_GAMECONTROLLERCONFIG="$sdl_controllerconfig"
# the game's options
[ -f "$GAMEDIR/port.env" ] && source "$GAMEDIR/port.env"
# no analog sticks (device_info.txt: ANALOG_STICKS=0) though the pad mapping names one: a pad without sticks
if [ "${ANALOG_STICKS:-2}" = 0 ]; then
  case "${UA_DPAD_STICK:-}" in auto|auto,both) export UA_DPAD_STICK=${UA_DPAD_STICK/auto/1} ;; esac
fi

chmod +x "$GAMEDIR/ua_host"
$GPTOKEYB2 "ua_host" -c "$GAMEDIR/darksidedetective.ini" &   # exit hotkey only
pm_platform_helper "$GAMEDIR/ua_host"
./ua_host "$GAMEDIR"
echo "game exited ($?)"

pm_finish
