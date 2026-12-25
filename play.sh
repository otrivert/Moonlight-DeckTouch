#!/bin/bash
set -eu
cd "$(dirname "$(readlink -f "$0")")"
export SDL_JOYSTICK_HIDAPI=1 SDL_JOYSTICK_HIDAPI_STEAMDECK=1 SDL_GAMECONTROLLER_ALLOW_STEAM_VIRTUAL_GAMEPAD=0 SDL_GAMECONTROLLER_IGNORE_DEVICES="" SDL_GAMECONTROLLERCONFIG="0300f617de2800000512000000036800,Steam Deck Controller,a:b0,a:b14,b:b1,x:b2,x:b12,y:b3,y:b15,back:b4,dpdown:h0.4,dpleft:h0.8,dpright:h0.2,dpup:h0.1,guide:b5,leftshoulder:b9,leftstick:b7,leftstick:b13,lefttrigger:a4,leftx:a0,lefty:a1,misc1:b11,touchpad:b16,misc3:b19,misc4:b18,rightshoulder:b10,rightstick:b8,righttrigger:a5,rightx:a2,righty:a3,start:b6,platform:Linux,"
umask 077
root=$PWD
export XDG_CONFIG_HOME="$root/private/config" XDG_DATA_HOME="$root/private/data" XDG_CACHE_HOME="$root/private/cache"
export APPDIR="$root/runtime/release-app"
export LD_LIBRARY_PATH="$root/runtime/dpadlib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
if [[ ! -x "$APPDIR/usr/bin/moonlight" ]]; then
 echo 'Run install.sh first' >&2
 exit 1
fi
exec "$APPDIR/AppRun" "$@"
