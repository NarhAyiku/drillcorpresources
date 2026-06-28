# Animations (Manim)

Offline-rendered animated explainers for the DrillCorp Resources site. Manim is
a Python animation library — it renders **at build time on a developer machine**,
not in the browser. The committed video files in `../public/videos/` are what the
site actually serves; this folder is the source that produces them.

## Layout

```
animations/
├── brand.py             # color + font tokens mirrored from src/styles/global.css
├── manim.cfg            # 1920x1080 @ 30fps, background #111111
├── assets/              # SVGs reused in scenes (e.g. the DrillCorp mark)
├── scenes/              # one Scene class per explainer
├── render.sh            # manim -> ffmpeg (mp4 + webm + poster) -> manifest.json
└── requirements.txt     # pinned manim + full dependency graph
```

## Prerequisites (one-time)

System packages (Debian/Ubuntu):

```bash
sudo apt-get install -y python3-venv libcairo2-dev libpango1.0-dev ffmpeg fonts-inter
```

**Fonts are critical.** Manim resolves `font="Oswald"` / `font="Inter"` against
system fonts via fontconfig — NOT the site's Google Fonts CDN link. If they're
missing, text silently falls back to DejaVu Sans and won't match the live site.
Install Oswald (the Google Fonts TTF covers all weights) into `~/.fonts/`, then:

```bash
fc-cache -f
fc-list | grep -iE "oswald|inter"   # must list both before rendering
```

`render.sh` hard-fails if either font is missing.

## Setup

```bash
npm run anim:install     # creates animations/.venv and installs pinned deps
```

If a `pycairo`/`meson` build fails with `Permission denied` (because `/tmp` is
mounted `noexec`), point the build at an executable temp dir:

```bash
TMPDIR="$PWD/animations/.buildtmp" animations/.venv/bin/pip install -r animations/requirements.txt
```

## Render

```bash
QUALITY=ql npm run anim:render   # fast 480p15 draft to check composition
npm run anim:render              # production 1080p30 (default)
```

Outputs (committed): `../public/videos/<slug>.{mp4,webm,jpg}` + `manifest.json`.

Adding a scene: drop `scenes/<name>.py` with a `Scene` subclass, import tokens
from `brand`, then add a `file.py:SceneClass:output-slug` line to the `SCENES`
array in `render.sh`.

## Constraints

- No LaTeX. Avoid `Tex` / `MathTex` (LaTeX isn't installed and isn't needed).
- `astro build` stays Python-free — never chain `anim:*` into `build`.
