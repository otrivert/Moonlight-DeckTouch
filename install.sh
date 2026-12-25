#!/bin/bash
set -euo pipefail
umask 077
image=$(realpath -e -- "${1:?Usage: bash install.sh /path/to/Moonlight.AppImage}")
cd "$(dirname "$(readlink -f "$0")")"
root=$PWD
for tool in as ld objcopy nm python3 sha256sum; do command -v "$tool" >/dev/null || { echo "Missing $tool"; exit 1; }; done
[[ $(uname -m) == x86_64 && -f "$image" && -x "$image" ]] || { echo 'Expected executable x86_64 AppImage'; exit 1; }
[[ $(sha256sum < "$image" | cut -d' ' -f1) == 0519d5899a6c91bf041c6c280f639e06708c8d45573f01ff19e76390603b0ad9 ]] || { echo 'Unsupported build. Only the exact V+ 6.6.1 x86_64 build in README is supported.'; exit 1; }
[[ ! -e runtime ]] || { echo 'Already installed. Use a fresh folder.'; exit 1; }
stage=$(mktemp -d "$root/.build.XXXXXXXX")
cd "$stage"
"$image" --appimage-extract >/dev/null
cp -n "$root"/{pressure,dpad,release}.S .
mkdir -p release-app/usr/bin
for x in lib plugins qml share translations; do ln -s "../../squashfs-root/usr/$x" release-app/usr/; done
ln -s ../squashfs-root/opt release-app/opt
cp -n squashfs-root/AppRun release-app/
cp -n squashfs-root/usr/bin/{qt.conf,moonlight-clipboard-helper} release-app/usr/bin/
python3 -I "$root/build-dpad.py" 5000 3000 dpadlib
python3 -I "$root/make-release.py"
sha256sum -c <<'CHECK'
463888c48f14e00d8f52dcdaeb11b449f40b3c6ed3303d6708eeef4341af7385  dpadlib/libSDL3.so.0
e9d21af52620a1e460d153aed2233be3d47fa408381a66cf32edcd6128adb9fe  release-app/usr/bin/moonlight
CHECK
cd "$root"
mv -nT "$stage" runtime
chmod u+x play.sh
echo "Steam target: \"$root/play.sh\""
