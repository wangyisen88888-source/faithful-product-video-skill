#!/usr/bin/env bash
# Extract QC frames from a generated clip: start, middle, and final hold.
#
# Usage:
#   scripts/extract_frames.sh clip.mp4 [output-dir]
#
# Frames are written as frame-start.jpg, frame-mid.jpg, frame-end.jpg and
# frame-hold.jpg (0.3s before the end) so product text can be counted
# character by character against the original photo.
set -euo pipefail

clip="${1:?usage: extract_frames.sh clip.mp4 [output-dir]}"
outdir="${2:-qc-frames}"
mkdir -p "$outdir"

duration="$(ffprobe -v quiet -show_entries format=duration \
  -of csv=p=0 "$clip")"
mid="$(awk -v d="$duration" 'BEGIN { printf "%.2f", d / 2 }')"
hold="$(awk -v d="$duration" 'BEGIN { printf "%.2f", (d > 0.3 ? d - 0.3 : 0) }')"

extract() {
  local at="$1" name="$2"
  ffmpeg -v quiet -y -ss "$at" -i "$clip" -frames:v 1 "$outdir/$name"
  echo "$outdir/$name (at ${at}s)"
}

extract 0 frame-start.jpg
extract "$mid" frame-mid.jpg
extract "$hold" frame-hold.jpg
echo "duration: ${duration}s"
echo "Now count every product character in frame-hold.jpg against the original."
