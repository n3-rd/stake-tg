#!/usr/bin/env bash
# Regenerates the placeholder banner/gift art with ImageMagick.
# Replace assets/banner.png and assets/gift.png with real artwork any time.
set -euo pipefail

cd "$(dirname "$0")/.."
mkdir -p assets

FONT="/usr/share/fonts/julietaula-montserrat-fonts/Montserrat-Bold.otf"
FONT_XBOLD="/usr/share/fonts/julietaula-montserrat-fonts/Montserrat-ExtraBold.otf"
GOLD="#e9b94f"
GOLD_LIGHT="#f4d18a"
NAVY="#0a101c"

# ---------------------------------------------------------------- banner ----
magick -size 1280x640 "gradient:#080e19-#111c31" \
  -fill "#17439e" -draw "polygon 0,0 560,0 430,640 0,640" \
  -fill "#123376" -draw "polygon 430,0 560,0 430,640 360,640" \
  -fill "rgba(255,255,255,0.03)" -draw "circle 120,90 260,90" \
  -fill "rgba(255,255,255,0.03)" -draw "circle 520,600 640,600" \
  -fill "rgba(233,185,79,0.05)" -draw "circle 980,520 1120,520" \
  -stroke "#2b3f66" -strokewidth 2 -fill "#0e192b" \
  -draw "roundrectangle 650,120 1170,520 44,44" \
  -stroke "rgba(233,185,79,0.35)" -strokewidth 3 \
  -draw "roundrectangle 662,132 1158,508 36,36" \
  -stroke none \
  -fill "#1b2a47" -draw "roundrectangle 760,290 1068,335 10,10" \
  -fill "#16233b" -draw "rectangle 782,335 1046,495" \
  -fill "$GOLD" -draw "rectangle 888,290 940,495" \
  -fill "$GOLD_LIGHT" -draw "rectangle 782,302 1046,323" \
  -fill "$GOLD_LIGHT" -draw "ellipse 848,268 62,34 0,360" \
  -fill "$GOLD_LIGHT" -draw "ellipse 980,268 62,34 0,360" \
  -fill "#f7dd9a" -draw "circle 914,272 914,300" \
  -fill "#f7dd9a" -draw "polygon 720,210 728,232 750,240 728,248 720,270 712,248 690,240 712,232" \
  -fill "#f7dd9a" -draw "polygon 1110,430 1116,446 1132,452 1116,458 1110,474 1104,458 1088,452 1104,446" \
  -fill "#c9d6ef" -draw "polygon 1130,180 1135,193 1148,198 1135,203 1130,216 1125,203 1112,198 1125,193" \
  -font "$FONT" -kerning 6 -pointsize 26 -fill "$GOLD_LIGHT" \
  -annotate +74+228 "TELEGRAM BOT" \
  -font "$FONT_XBOLD" -kerning 0 -pointsize 108 -fill white \
  -annotate +68+340 "VIP" \
  -font "$FONT_XBOLD" -pointsize 74 -fill white \
  -annotate +68+425 "REWARDS" \
  -fill "$GOLD" -draw "rectangle 72,462 300,466" \
  -font "$FONT" -pointsize 27 -fill "#a9bade" \
  -annotate +72+512 "Exclusive rewards inside" \
  assets/banner.png

# ------------------------------------------------------------------ gift ----
magick -size 800x800 "gradient:#0a1322-#101d33" \
  -fill "rgba(233,185,79,0.06)" -draw "circle 400,430 700,430" \
  -fill "rgba(233,185,79,0.05)" -draw "circle 400,430 620,430" \
  -fill "rgba(233,185,79,0.05)" -draw "circle 400,430 540,430" \
  -stroke "#2c4066" -strokewidth 3 -fill "#203152" \
  -draw "roundrectangle 225,325 575,400 14,14" \
  -stroke "#2c4066" -strokewidth 3 -fill "#182742" \
  -draw "roundrectangle 250,395 550,645 8,8" \
  -stroke none -fill "$GOLD" -draw "rectangle 380,330 420,645" \
  -fill "$GOLD_LIGHT" -draw "rectangle 228,348 572,372" \
  -fill "$GOLD_LIGHT" -draw "ellipse 345,308 66,36 0,360" \
  -fill "$GOLD_LIGHT" -draw "ellipse 455,308 66,36 0,360" \
  -fill "#f7dd9a" -draw "circle 400,315 400,346" \
  -fill "#f7dd9a" -draw "polygon 205,230 215,258 243,268 215,278 205,306 195,278 167,268 195,258" \
  -fill "#f7dd9a" -draw "polygon 600,240 607,259 626,266 607,273 600,292 593,273 574,266 593,259" \
  -fill "#c9d6ef" -draw "polygon 620,530 626,547 643,553 626,559 620,576 614,559 597,553 614,547" \
  -fill "#c9d6ef" -draw "polygon 180,560 185,574 199,579 185,584 180,598 175,584 161,579 175,574" \
  assets/gift.png

echo "Wrote assets/banner.png and assets/gift.png"
