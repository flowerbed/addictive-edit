#!/bin/bash
# prepare.sh CLIP PROJECT [MUSIC]   Makes a project folder: 25 fps copy, person mattes, voice, beat map. Mac only (uses Apple's person detector).
set -e; H="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$2/raw" "$2/kit/sfx"; P="$(cd "$2" && pwd)"
[ -n "$3" ] && M="$(cd "$(dirname "$3")" && pwd)/$(basename "$3")"
ffmpeg -v error -y -i "$1" -vf "fps=25,scale='min(1920,iw)':-2" -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a aac "$P/source.mp4"
ffmpeg -v error -y -i "$P/source.mp4" -ac 1 -ar 48000 "$P/kit/voice.wav"
cp "$H"/kit/*.js "$P/kit/"; N="$H/scripts/node_modules/three"; cp "$N"/build/three.module.js "$N"/build/three.core.js "$P/kit/"; cp -R "$N/examples/jsm" "$P/kit/jsm"
[ -x "$H/scripts/matte" ] || swiftc -O "$H/scripts/matte.swift" -o "$H/scripts/matte"
"$H/scripts/matte" "$P/source.mp4" "$P/raw" 0 100000
if [ -n "$M" ]; then ffmpeg -v error -y -i "$M" -ar 48000 "$P/kit/music.wav"; python3 "$H/scripts/beats.py" "$P/kit/music.wav" "$P/kit/music.json"; fi
echo "Next: python3 $H/scripts/cutout.py $P --test 20, look at test.jpg, then run it without --test"
