#!/usr/bin/env bash
# Render Manim scenes -> web-optimized MP4 + WebM + poster, then write a
# manifest the Astro component consumes. Run manually (NOT part of `astro build`):
#
#     npm run anim:render          # all scenes
#     QUALITY=ql npm run anim:render   # fast draft (480p15)
#
# Outputs land in ../public/videos/ and are committed as assets.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
VENV="$HERE/.venv"
OUT="$ROOT/public/videos"
QUALITY="${QUALITY:-qh}"          # qh=1080p30 (prod), ql=480p15 (draft)
export TMPDIR="${TMPDIR:-$HERE/.buildtmp}"
mkdir -p "$OUT" "$TMPDIR"

# --- prerequisite: brand fonts must be installed system-wide ----------------
# Capture once: `fc-list | grep -q` would SIGPIPE fc-list and trip `pipefail`.
FONTS="$(fc-list)"
if ! grep -qi oswald <<< "$FONTS" || ! grep -qi inter <<< "$FONTS"; then
  echo "ERROR: Oswald and/or Inter not found by fontconfig." >&2
  echo "       Manim would silently fall back to DejaVu Sans and break the brand." >&2
  echo "       Install the fonts and run: fc-cache -f" >&2
  exit 1
fi

# --- scene registry: scene_file.py : SceneClass : output-slug ---------------
SCENES=(
  "voltaian_timeline.py:VoltaianTimeline:voltaian-timeline"
)

MANIFEST="$OUT/manifest.json"
echo "{" > "$MANIFEST"
first=1

for entry in "${SCENES[@]}"; do
  IFS=":" read -r file klass slug <<< "$entry"
  echo "=== rendering $klass ($QUALITY) -> $slug ==="

  "$VENV/bin/manim" render "-$QUALITY" --disable_caching \
    --media_dir "$HERE/media" --fps 30 \
    --format mp4 -o "$slug" \
    "$HERE/scenes/$file" "$klass"

  # locate the manim master (quality dir varies: 1080p30 / 480p15 / ...)
  MASTER="$(find "$HERE/media/videos" -name "$slug.mp4" -print -quit)"
  if [[ -z "$MASTER" ]]; then echo "render produced no mp4 for $slug" >&2; exit 1; fi

  # 1) web H.264 MP4 — yuv420p (iOS/Safari) + faststart (instant playback), no audio
  ffmpeg -y -loglevel error -i "$MASTER" \
    -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 23 -preset slow \
    -movflags +faststart -an "$OUT/$slug.mp4"

  # 2) WebM/VP9 sibling — smaller, modern browsers prefer it
  ffmpeg -y -loglevel error -i "$MASTER" \
    -c:v libvpx-vp9 -crf 33 -b:v 0 -pix_fmt yuv420p -an -row-mt 1 \
    "$OUT/$slug.webm"

  # 3) poster — a frame from the final brand lockup (0.4s before the end)
  DUR="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$MASTER")"
  POSTER_AT="$(awk "BEGIN{d=$DUR-0.4; print (d>0)?d:0}")"
  ffmpeg -y -loglevel error -ss "$POSTER_AT" -i "$MASTER" \
    -frames:v 1 -q:v 3 "$OUT/$slug.jpg"

  # 4) manifest entry (via ffprobe)
  read -r W H FPS <<< "$(ffprobe -v error -select_streams v:0 \
    -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$OUT/$slug.mp4" \
    | awk -F, '{split($3,a,"/"); printf "%s %s %d", $1, $2, (a[2]?a[1]/a[2]:a[1])}')"
  BYTES_MP4="$(stat -c%s "$OUT/$slug.mp4")"
  BYTES_WEBM="$(stat -c%s "$OUT/$slug.webm")"

  [[ $first -eq 0 ]] && echo "," >> "$MANIFEST"
  first=0
  cat >> "$MANIFEST" <<JSON
  "$slug": {
    "mp4": "/videos/$slug.mp4",
    "webm": "/videos/$slug.webm",
    "poster": "/videos/$slug.jpg",
    "width": $W, "height": $H, "fps": $FPS,
    "durationSec": $DUR, "bytesMp4": $BYTES_MP4, "bytesWebm": $BYTES_WEBM
  }
JSON

  echo "    mp4=$(( BYTES_MP4/1024 ))KB  webm=$(( BYTES_WEBM/1024 ))KB  ${W}x${H}@${FPS}  ${DUR}s"
done

echo "}" >> "$MANIFEST"
echo "=== done. manifest -> $MANIFEST ==="
