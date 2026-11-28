"""Parametric scientific sketches. Positions use a shared 500 × 132 drawing space."""


def arrow(s, g, d, color="ink"):
    s.path(g, d, stroke=color, end=f"url(#arrow-{color})")


def axes(s, g, x, top, right, bottom):
    arrow(s, g, f"M{x} {bottom} Q{x - 0.8} {(bottom + top) / 2} {x} {top}", "muted")
    arrow(s, g, f"M{x} {bottom} Q{(right + x) / 2} {bottom + 1} {right} {bottom}", "muted")


def discovery(s, g, labels, accent):
    # The mesh follows the U-shaped cut. Its mid-row sags below the notch root.
    beam = s.group(g, "translate(21 48)")
    s.path(beam, "M0 0 H39 V6 A10 10 0 0 0 59 6 V0 Q106 -0.6 156 0 "
           "V33 Q80 34 0 33 Z", fill=accent, weight=2.25)
    for x, top in [(20, 0), (39, 6), (49, 16), (59, 6), (81, 0), (108, 0), (133, 0)]:
        s.path(beam, f"M{x} {top+1} V32", stroke="contour", weight=1)
    s.path(beam, "M1 17 H22 C35 17 39 24 49 24 S65 17 81 17 H155",
           stroke="contour", weight=1)
    s.path(beam, "M0 -5 Q-0.6 15 0 38", weight=2.5)
    for y in range(-3, 38, 7):
        s.path(beam, f"M0 {y} l-7 6", weight=1.4)
    arrow(s, beam, "M156 -29 Q155 -17 156 -3")
    s.label(beam, 165, -17, "P", size=16, color="ink")

    s.path(g, "M207 65 q15 -1 29 0", stroke="muted", weight=1.3, end="url(#arrow-muted)")
    plot = s.group(g, "translate(279 0)")
    axes(s, plot, 0, 14, 188, 104)
    s.label(plot, 0, 0, labels["force"], size=15, anchor="middle").set(
        "transform", "translate(-10 60) rotate(-90)")
    s.label(plot, 93, 125, labels["displacement"], size=15, anchor="middle")

    # Three responses rise throughout. A fourth reaches a peak and softens.
    for curve, color, dash in [
        ("M0 104 Q76 74 165 17", "ink", None),
        ("M0 104 Q76 91 165 61", "blueInk", "7 3"),
        ("M0 104 Q76 101 165 81", "muted", None),
    ]:
        s.path(plot, curve, stroke=color, weight=1.9, dash=dash)
    pen = accent + "Ink"
    s.path(plot, "M0 104 C36 86 65 40 105 34 C130 30 149 37 165 46",
           stroke=pen, weight=2.5)
    s.dot(plot, 165, 46, 2.5, "paper", pen, 1.4)
    s.text(plot, 174, 45, "?", 20, weight=700, color=pen).set("transform", "rotate(7 174 45)")


def inverse(s, g, labels, accent):
    # Section through the ball-ended punch, clamping rings, specimen and die.
    for left, right in [(27, 85), (137, 195)]:
        s.path(g, f"M{left} 68 h{right - left} v14 h-{right - left}Z", fill="blue")
        s.path(g, f"M{left} 89 h{right - left} v27 h-{right - left}Z", fill="blue")
        for dx in range(5, right - left - 8, 12):
            s.path(g, f"M{left + dx} 114 l10 -12", stroke="contour", weight=1.15)
    s.path(
        g,
        "M21 83 Q54 82 82 83 C94 84 95 102 111 103 C127 103 130 84 140 83 Q169 83 201 82 "
        "L201 87 L140 88 C130 90 125 108 111 108 C94 108 91 90 81 88 L21 88Z",
        fill="gold",
        weight=1.65,
    )
    s.path(g, "M95 42 Q111 40 127 42 L127 84 C127 104 96 106 95 85Z", fill="white", weight=2.5)
    arrow(s, g, "M111 9 Q110 20 111 35")
    s.label(g, 124, 26, "F", size=17)
    axes(s, g, 239, 31, 478, 108)
    s.label(g, 237, 18, labels["force"])
    s.label(g, 476, 128, labels["travel"], anchor="end")
    s.path(
        g,
        "M244 106 C264 101 273 77 290 63 S332 46 359 42 S410 31 434 37 Q448 40 458 51",
        stroke=accent + "Ink",
        weight=3.1,
    )
    for x, y in [
        (256, 101),
        (276, 78),
        (295, 62),
        (326, 49),
        (354, 44),
        (383, 36),
        (414, 34),
        (439, 41),
        (455, 48),
    ]:
        s.dot(g, x, y, 3.2, "paper", "ink", 1.7)
    s.dot(g, 321, 12, 3.2, "paper", "ink", 1.7)
    s.label(g, 331, 17, labels["test"])
    s.path(g, "M394 12 h18", stroke=accent + "Ink", weight=2.8)
    s.label(g, 420, 17, labels["model"])


def design(s, g, labels, accent):
    # Equal span, central load and supports. The top chord and web are design variables.
    patterns = [
        ([(0, 78), (33, 58), (66, 39), (99, 57), (132, 78)], [(1, 1), (1, 2), (2, 2), (2, 3), (3, 3)]),
        ([(0, 78), (33, 47), (66, 41), (99, 47), (132, 78)], [(1, 1), (1, 2), (2, 2), (3, 2), (3, 3)]),
        ([(0, 78), (33, 48), (66, 48), (99, 48), (132, 78)], [(1, 1), (2, 1), (2, 2), (2, 3), (3, 3)]),
    ]
    for i, (top, web) in enumerate(patterns):
        p = s.group(g, f"translate({6 + i * 169} 0)")
        color = accent + "Ink" if i == 1 else "ink"
        chord = "M" + " L".join(f"{x} {y}" for x, y in top) + " L0 78Z"
        s.path(p, chord, fill=accent if i == 1 else "white", stroke=color, weight=2.7)
        for a, b in web:
            x, y = top[a]
            s.path(p, f"M{x} {y} L{33 * b} 78", stroke=color, weight=1.9)
        for x, y in top + [(33, 78), (66, 78), (99, 78)]:
            s.dot(p, x, y, 2.3, "paper", color, 1.4)
        for x in (0, 132):
            s.path(p, f"M{x} 81 l-5 8 h10Z", fill="white", weight=1.5)
        s.path(p, "M-8 92 h16 M124 96 h16", stroke="muted", weight=1.5)
        for x in (129, 135):
            s.dot(p, x, 92, 1.8, "white", "muted", 1.2)
        arrow(s, p, f"M66 9 v{top[2][1] - 14}")
        s.label(p, 66, 120, labels["candidates"][i], anchor="middle", size=19, color=color)
        if i == 1:
            s.path(p, "M81 115 l4 4 9 -10", stroke=color, weight=2.4)


def sequential(s, g, labels, accent):
    # A policy graph and a scan domain joined by two directed signals.
    left = [(30, 59), (63, 35), (64, 82), (101, 30), (102, 59), (102, 88)]
    for a, b in [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (2, 5)]:
        x, y = left[a]
        xx, yy = left[b]
        s.path(
            g, f"M{x} {y} Q{(x + xx) / 2} {(y + yy) / 2 - 1.2} {xx} {yy}", stroke="muted", weight=1.65
        )
    for i, (x, y) in enumerate(left):
        s.dot(g, x, y, 6.8, accent if i in (0, 1, 3) else "white", "ink", 2)
    s.label(g, 66, 121, labels["agent"], anchor="middle")
    arrow(s, g, "M124 52 C166 34 242 33 297 48", accent + "Ink")
    arrow(s, g, "M297 75 C243 95 168 96 124 78", "ink")
    s.label(g, 209, 26, labels["action"], anchor="middle", color=accent + "Ink")
    s.label(g, 211, 117, labels["feedback"], anchor="middle")
    s.path(g, "M317 81 l35 -47 124 6 -32 50Z", fill="blue", weight=2)
    s.path(g, "M317 81 l127 9 32 -50 v7 l-32 51 -127 -10Z", fill="white", weight=1.7)
    for x in (376, 401, 426, 451):
        s.path(g, f"M{x} {36 + (x - 376) * 0.045:.1f} l-32 47", stroke="rule", weight=1)
    for dx, dy in [(0, 0), (-7, 10), (-14, 20)]:
        s.path(g, f"M{344 + dx} {47 + dy} l123 7", stroke="rule", weight=1)
    s.path(
        g,
        "M338 75 l84 5 q6 1 8 -4 q2 -3 -4 -4 l-78 -5 q-5 -1 -2 -4 q1 -3 7 -2 l78 5",
        stroke=accent + "Ink",
        weight=2.8,
    )
    s.path(g, "M437 29 l-11 32 16 -29", fill="gold", stroke="goldInk", weight=1.5)
    s.path(g, "M437 16 l15 6 -7 13 -11 -4Z", fill="white", weight=1.8)
    s.dot(g, 427, 63, 3.3, "gold", "goldInk", 1.5)
    s.label(g, 397, 121, labels["environment"], anchor="middle")


SKETCHES = {"discovery": discovery, "inverse": inverse, "design": design, "sequential": sequential}
