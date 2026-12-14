#!/usr/bin/env bash
# Pre-grade the selected (aurat-safe) source segments into 1080x1920 / 30 fps mezzanine clips.
# Usage: tools/prep_media.sh <RAW_DIR>   (RAW_DIR holds the untouched Google Drive downloads)
# Original files are only read, never modified.
set -euo pipefail
RAW="${1:?raw dir}"
OUT="$(cd "$(dirname "$0")/.." && pwd)/assets/footage"
mkdir -p "$OUT"
TMP="$(mktemp -d)"

# Colour looks (baked here, not in CSS)
FLORAL="eq=brightness=0.02:contrast=1.06:saturation=1.18:gamma=1.02,colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.01"
WARM="eq=brightness=0.0:contrast=1.10:saturation=1.15,colorbalance=rs=0.07:gs=0.02:bs=-0.07:rm=0.05:bm=-0.05:rh=0.03:bh=-0.04"
VIGN="vignette=angle=PI/5"
FINISH="hqdn3d=2:1.5:4:3,scale=1080:1920:flags=lanczos,unsharp=5:5:0.55:5:5:0.0,$VIGN,fps=30,format=yuv420p"

# name src start dur cropX(0..1 of spare width) look stabilise slowmo
clip () {
  local name=$1 src=$2 ss=$3 dur=$4 cx=$5 look=$6 stab=$7 slow=$8
  local look_f; [[ $look == warm ]] && look_f=$WARM || look_f=$FLORAL
  local pre="crop=w='floor(ih*9/16/2)*2':h=ih:x='(iw-ow)*$cx':y=0"
  local s=""
  if [[ $stab == 1 ]]; then
    ffmpeg -v error -y -ss "$ss" -t "$dur" -i "$RAW/$src" -vf "vidstabdetect=shakiness=6:accuracy=12:result=$TMP/$name.trf" -f null -
    s="vidstabtransform=input=$TMP/$name.trf:smoothing=24:zoom=4:optzoom=0,"
  fi
  local sm=""
  if [[ $slow != 1 ]]; then
    sm="setpts=PTS/$slow,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,"
  fi
  ffmpeg -v error -y -ss "$ss" -t "$dur" -i "$RAW/$src" -an \
    -vf "${s}${pre},${sm}${look_f},$FINISH" \
    -c:v libx264 -preset slow -crf 16 -profile:v high -movflags +faststart "$OUT/$name.mp4"
  echo "$name  <- $src @ $ss +$dur  look=$look stab=$stab slow=$slow"
}

#    name              source                         start dur  cropX look   stab slow
clip hook_petal_drop   vid_200514.mp4                 15.0  2.4  1.0   floral 0    0.5
clip hook_sauna        vid_193628.mp4                 6.75  1.6  0.5   warm   1    1
clip hook_petal_pov    vid_193628.mp4                 2.2   3.0  0.5   floral 1    1
clip bath_sprinkle_a   vid_200514.mp4                 13.4  3.8  1.0   floral 0    1
clip bath_sprinkle_b   vid_200514.mp4                 33.0  3.6  1.0   floral 0    1
clip bath_full         vid_200514.mp4                 39.4  8.2  0.6   floral 0    1
clip petals_pan        vid_200514_2.mp4               0.4   7.8  0.5   floral 1    1
clip sauna_a           vid_193628.mp4                 6.75  3.45 0.5   warm   1    1
clip sauna_b           vid_200515.mp4                 0.0   4.2  0.25  warm   1    1

# Dim, softened background plates for graphic scenes (blur baked here)
for n in petals_pan sauna_b bath_full; do
  ffmpeg -v error -y -i "$OUT/$n.mp4" -vf "gblur=sigma=14,eq=brightness=-0.20:saturation=0.85,format=yuv420p" \
    -c:v libx264 -preset slow -crf 20 -movflags +faststart "$OUT/${n}_bg.mp4"
  echo "${n}_bg"
done
rm -rf "$TMP"
