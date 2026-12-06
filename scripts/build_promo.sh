#!/usr/bin/env bash
# Builds the 16:9 promo banner (960x540) plus a 640x360 downscale,
# for the bot description, channel posts, or link previews.
set -euo pipefail

cd "$(dirname "$0")/.."
mkdir -p assets

FONT="/usr/share/fonts/julietaula-montserrat-fonts/Montserrat-Bold.otf"
FONT_XBOLD="/usr/share/fonts/julietaula-montserrat-fonts/Montserrat-ExtraBold.otf"
GOLD="#e9b94f"

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

magick assets/gift.png -resize 360x360 \
  \( -size 360x360 xc:black -fill white -draw "circle 180,180 180,4" -blur 0x1 \) \
  -alpha off -compose CopyOpacity -composite "$TMP/gift_circle.png"

magick -size 960x540 "radial-gradient:#070c15-#1b2c4b" \
  -fill "#17439e" -draw "polygon 0,0 470,0 350,540 0,540" \
  -fill "#123376" -draw "polygon 470,0 560,0 440,540 350,540" \
  -fill none -stroke "rgba(233,185,79,0.55)" -strokewidth 4 \
  -draw "circle 710,270 710,80" \
  -fill "#0b1424" -stroke none -draw "circle 710,270 710,84" \
  "$TMP/gift_circle.png" -geometry +530+90 -composite \
  -font "$FONT" -kerning 5 -pointsize 20 -fill "#f4d18a" \
  -annotate +64+150 "TELEGRAM BOT" \
  -font "$FONT_XBOLD" -kerning 0 -pointsize 80 -fill white \
  -annotate +60+245 "VIP" \
  -font "$FONT_XBOLD" -pointsize 56 -fill white \
  -annotate +60+315 "REWARDS" \
  -fill "$GOLD" -draw "rectangle 62,342 260,346" \
  -font "$FONT" -pointsize 22 -fill "#b9c8e6" \
  -annotate +62+390 "Claim your exclusive bonus" \
  -fill "$GOLD" -draw "roundrectangle 60,410 300,472 31,31" \
  -font "$FONT_XBOLD" -pointsize 20 -fill "#10182b" \
  -annotate +100+447 "CLAIM BONUS" \
  assets/promo-960x540.png

magick assets/promo-960x540.png -filter Lanczos -resize 640x360 \
  assets/promo-640x360.png

echo "Wrote assets/promo-960x540.png and assets/promo-640x360.png"
