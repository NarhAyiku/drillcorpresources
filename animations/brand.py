"""DrillCorp Resources brand tokens for Manim scenes.

Mirrors src/styles/global.css (lines 6-50) so rendered videos match the
live site exactly. Keep this in sync if the site palette changes.
"""

from manim import ManimColor, rate_functions

# Palette (mirrors --black / --gold / --gold-bright / --gold-deep)
INK = ManimColor("#111111")
GOLD = ManimColor("#c9a227")
GOLD_BRIGHT = ManimColor("#e0b733")
GOLD_DEEP = ManimColor("#8a6d12")
WHITE = ManimColor("#ffffff")
SOFT = ManimColor("#888888")

# Typography — must be installed as SYSTEM fonts (fontconfig), NOT the
# site's Google Fonts CDN link. Verify with: fc-list | grep -iE "oswald|inter"
FONT_DISPLAY = "Oswald"  # headings, uppercase
FONT_BODY = "Inter"      # body text

# Motion — approximates the site's cubic-bezier(0.16, 1, 0.3, 1) easing
# (fast out, long settle) used via --ease / --dur (280ms).
EASE = rate_functions.ease_out_expo
