#!/usr/bin/env bash
# Builds a 1024x1024 bot profile picture from the gift artwork.
# Telegram crops avatars to a circle, so all content stays well inside the edge.
set -euo pipefail

cd "$(dirname "$0")/.."
mkdir -p assets

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

# Circular-masked gift so its square canvas never shows through.
magick assets/gift.png -resize 820x820 \
  \( -size 820x820 xc:black -fill white -draw "circle 410,410 410,8" -blur 0x1 \) \
  -alpha off -compose CopyOpacity -composite "$TMP/gift_circle.png"

magick -size 1024x1024 "radial-gradient:#070c15-#1b2c4b" \
  -fill none -stroke "rgba(233,185,79,0.55)" -strokewidth 6 \
  -draw "circle 512,512 512,44" \
  "$TMP/gift_circle.png" -gravity center -composite \
  assets/avatar.png

echo "Wrote assets/avatar.png"
