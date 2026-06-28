"""Voltaian Basin campaign-timeline explainer for DrillCorp Resources.

A disciplined, editorial walk through the four phases of the exploration
programme. Content mirrors the `timeline` array in
src/pages/voltaian-basin.astro so the video and the static page agree.

Render:
    manim -ql scenes/voltaian_timeline.py VoltaianTimeline   # smoke test
    manim -qh scenes/voltaian_timeline.py VoltaianTimeline   # production
(1920x1080 @ 30fps and bg #111111 come from animations/manim.cfg)
"""

import os
import sys

from manim import (
    Scene, VGroup, Text, Line, Dot, Circle, Arrow, SVGMobject,
    Create, FadeIn, FadeOut, GrowArrow, Transform, LaggedStart,
    UP, DOWN, LEFT, RIGHT, ORIGIN,
)

# Allow `import brand` whether manim is launched from animations/ or repo root.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from brand import (  # noqa: E402
    INK, GOLD, GOLD_BRIGHT, GOLD_DEEP, WHITE, SOFT,
    FONT_DISPLAY, FONT_BODY, EASE,
)

ASSET_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
MARK_SVG = os.path.join(ASSET_DIR, "drillcorp-mark.svg")

# (number, title, when, caption) — sourced from voltaian-basin.astro:17-46
PHASES = [
    ("01", "EXPLORATION PREPARATION", "Underway",
     "Geological assessment, technical planning, and service-ecosystem mobilisation."),
    ("02", "FIRST ONSHORE WELL", "Planned: late 2026 – early 2027",
     "Ghana's first modern onshore exploration well under GNPC Explorco."),
    ("03", "APPRAISAL & DATA EVALUATION", "Following first well",
     "Formation evaluation and new subsurface data to de-risk the basin."),
    ("04", "FUTURE DEVELOPMENT POTENTIAL", "Long-term horizon",
     "A multi-year pipeline of appraisal, development, and infrastructure."),
]

NODE_X = [-5.2, -1.75, 1.75, 5.2]   # evenly spaced across the 16:9 frame
TRACK_Y = 0.4                         # baseline height


def tracked(s: str, spacing: str = "  ") -> str:
    """Cheap letter-tracking for Oswald (Manim has no native tracking)."""
    return spacing.join(list(s))


class VoltaianTimeline(Scene):
    def construct(self):
        self.camera.background_color = INK
        self.intro()
        nodes, baseline = self.build_track()
        for i in range(len(PHASES)):
            self.activate(nodes, i)
        self.pulse(baseline)
        self.resolve(nodes)

    # ------------------------------------------------------------------ #
    # Beat 1 — title card with the drawing-in brand mark
    # ------------------------------------------------------------------ #
    def intro(self):
        mark = SVGMobject(MARK_SVG).set_stroke(GOLD, width=2).scale(0.9)
        mark.set_fill(opacity=0).move_to(UP * 1.4)

        eyebrow = Text(tracked("CAMPAIGN TIMELINE"), font=FONT_DISPLAY,
                       color=GOLD, weight="MEDIUM").scale(0.34)
        eyebrow.next_to(mark, DOWN, buff=0.55)

        title = Text("The Path of the Exploration Programme",
                     font=FONT_DISPLAY, color=WHITE).scale(0.78)
        title.next_to(eyebrow, DOWN, buff=0.3)

        rule = Line(LEFT * 0.7, RIGHT * 0.7, color=GOLD, stroke_width=2)
        rule.next_to(eyebrow, UP, buff=0.3)

        self.play(Create(mark, run_time=1.4, rate_func=EASE))
        self.play(
            LaggedStart(
                Create(rule),
                FadeIn(eyebrow, shift=UP * 0.15),
                FadeIn(title, shift=UP * 0.2),
                lag_ratio=0.35, run_time=1.1, rate_func=EASE,
            )
        )
        self.wait(0.6)
        self.play(FadeOut(VGroup(mark, eyebrow, title, rule), run_time=0.5))
        self._mark_proto = mark  # reuse geometry in resolve

    # ------------------------------------------------------------------ #
    # Beat 2 — the full track and dim nodes
    # ------------------------------------------------------------------ #
    def build_track(self):
        baseline = Line(
            [NODE_X[0], TRACK_Y, 0], [NODE_X[-1], TRACK_Y, 0],
            color=GOLD_DEEP, stroke_width=2,
        )
        nodes = VGroup()
        for i, (num, *_rest) in enumerate(PHASES):
            dot = Dot([NODE_X[i], TRACK_Y, 0], radius=0.11,
                      color=SOFT).set_opacity(0.45)
            label = Text(num, font=FONT_DISPLAY, color=SOFT).scale(0.5)
            label.next_to(dot, UP, buff=0.28).set_opacity(0.55)
            nodes.add(VGroup(dot, label))

        self.play(Create(baseline, run_time=0.9, rate_func=EASE))
        self.play(
            LaggedStart(*[FadeIn(n, shift=UP * 0.1) for n in nodes],
                        lag_ratio=0.18, run_time=1.0, rate_func=EASE)
        )
        self.wait(0.3)
        self._detail = None   # fixed lower-third detail block, swapped per phase
        self._arrows = VGroup()  # connectors, collected for the resolve fade
        self._baseline = baseline
        return nodes, baseline

    def _make_detail(self, title_txt, when_txt, caption_txt):
        """Build the centered lower-third detail block for a phase."""
        title = Text(title_txt, font=FONT_DISPLAY, color=WHITE).scale(0.5)
        when = Text(when_txt, font=FONT_BODY, color=GOLD).scale(0.32)
        caption = Text(caption_txt, font=FONT_BODY, color=SOFT).scale(0.34)
        block = VGroup(title, when, caption).arrange(DOWN, buff=0.28)
        block.move_to(DOWN * 1.85)
        return block

    # ------------------------------------------------------------------ #
    # Beat 3 — sequential activation (one phase at a time)
    # ------------------------------------------------------------------ #
    def activate(self, nodes, i):
        num, title_txt, when_txt, caption_txt = PHASES[i]
        dot, num_label = nodes[i]

        # settle the previously-active node to a calm "done" gold
        if i > 0:
            prev_dot = nodes[i - 1][0]
            self.play(
                prev_dot.animate.set_color(GOLD_DEEP).scale(1 / 1.4),
                nodes[i - 1][1].animate.set_color(GOLD_DEEP).set_opacity(0.85),
                run_time=0.3, rate_func=EASE,
            )

        # one restrained ping halo (echoes the hero pin-ping)
        halo = Circle(radius=0.11, color=GOLD_BRIGHT, stroke_width=2)
        halo.move_to(dot.get_center())

        self.play(
            dot.animate.set_color(GOLD_BRIGHT).set_opacity(1).scale(1.4),
            num_label.animate.set_color(GOLD_BRIGHT).set_opacity(1),
            run_time=0.4, rate_func=EASE,
        )

        # swap the fixed lower-third detail block (no overlap, no clutter)
        detail = self._make_detail(title_txt, when_txt, caption_txt)
        if self._detail is None:
            self.play(
                halo.animate.scale(3).set_opacity(0),
                FadeIn(detail, shift=UP * 0.18),
                run_time=0.5, rate_func=EASE,
            )
        else:
            self.play(
                halo.animate.scale(3).set_opacity(0),
                FadeOut(self._detail, shift=UP * 0.12),
                FadeIn(detail, shift=UP * 0.18),
                run_time=0.5, rate_func=EASE,
            )
        self.remove(halo)
        self._detail = detail

        # connector arrow to the next node
        if i < len(PHASES) - 1:
            arrow = Arrow(
                [NODE_X[i] + 0.25, TRACK_Y, 0],
                [NODE_X[i + 1] - 0.25, TRACK_Y, 0],
                color=GOLD, stroke_width=3, buff=0,
                max_tip_length_to_length_ratio=0.06,
            )
            self.play(GrowArrow(arrow, run_time=0.55, rate_func=EASE))
            self._arrows.add(arrow)
        else:
            self.wait(0.5)

    # ------------------------------------------------------------------ #
    # Beat 4 — continuous pulse along the whole track
    # ------------------------------------------------------------------ #
    def pulse(self, baseline):
        if self._detail is not None:
            self.play(FadeOut(self._detail, run_time=0.3))
        glow = Dot(baseline.get_start(), radius=0.13, color=GOLD_BRIGHT)
        self.add(glow)
        from manim import MoveAlongPath
        self.play(MoveAlongPath(glow, baseline, run_time=1.6))
        self.play(FadeOut(glow, run_time=0.3))

    # ------------------------------------------------------------------ #
    # Beat 5 — resolve on the brand mark (poster frame)
    # ------------------------------------------------------------------ #
    def resolve(self, nodes):
        # final gold sweep across the whole completed track
        self.play(
            LaggedStart(*[
                VGroup(n[0], n[1]).animate.set_color(GOLD).set_opacity(0.9)
                for n in nodes
            ], lag_ratio=0.12, run_time=0.7, rate_func=EASE)
        )
        self.wait(0.3)

        # clear the track so the poster frame is a clean brand lockup on black
        track = VGroup(self._baseline, self._arrows, *nodes)
        self.play(FadeOut(track, run_time=0.5))

        mark = SVGMobject(MARK_SVG).set_stroke(GOLD, width=2).set_fill(opacity=0)
        mark.scale(0.75).move_to(UP * 0.85)
        wordmark = Text("DRILLCORP RESOURCES", font=FONT_DISPLAY,
                        color=WHITE).scale(0.62)
        wordmark.next_to(mark, DOWN, buff=0.4)
        self.play(
            FadeIn(mark, shift=UP * 0.15),
            FadeIn(wordmark, shift=UP * 0.15),
            run_time=0.8, rate_func=EASE,
        )
        self.wait(1.2)
