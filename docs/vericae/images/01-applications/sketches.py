"""Parametric scientific sketches. Positions use a shared 500 × 132 drawing space."""


def arrow(s, g, d, color="ink"):
    s.path(g, d, stroke=color, end=f"url(#arrow-{color})")


def axes(s, g, x, top, right, bottom):
    arrow(s, g, f"M{x} {bottom} Q{x - 0.8} {(bottom + top) / 2} {x} {top}", "muted")
    arrow(s, g, f"M{x} {bottom} Q{(right + x) / 2} {bottom + 1} {right} {bottom}", "muted")


def discovery(s, g, labels, accent):
    # Two similar cantilevers, with the same loading and support conventions.
    for y, length, depth in [(41, 86, 12), (94, 137, 19)]:
        left = 31
        tip = left + length
        s.path(
            g,
            f"M{left} {y} Q{left + length * 0.55} {y} {tip} {y + 3} "
            f"l0 {depth} Q{left + length * 0.45} {y + depth} {left} {y + depth}Z",
            fill=accent,
        )
        for i in range(1, 6):
            x = left + length * i / 6
            s.path(g, f"M{x} {y + i * 0.43} l0 {depth}", stroke="contour", weight=1.1)
        s.path(
            g,
            f"M{left} {y + depth / 2} Q{left + length / 2} {y + depth / 2} {tip} {y + depth / 2 + 3}",
            stroke="contour",
            weight=1,
        )
        s.path(g, f"M{left} {y - 5} v{depth + 12}", weight=2.6)
        for a in range(-4, depth + 6, 6):
            s.path(g, f"M{left - 7} {y + a + 5} l6 -5", weight=1.25)
        arrow(s, g, f"M{tip} {y - 24} l0 20")
    axes(s, g, 230, 26, 477, 108)
    s.label(g, 232, 15, labels["response"])
    s.label(g, 474, 128, labels["size"], anchor="end")
    s.path(g, "M247 101 Q338 75 458 33", stroke=accent + "Ink", weight=3)
    for x, y in [(254, 99), (279, 94), (312, 79), (337, 74), (371, 61), (403, 54), (446, 39)]:
        s.dot(g, x, y, 3.1, "ink", "ink", 1)
    s.path(g, "M404 56 l0 23", stroke="contour", weight=1.2, dash="3 4")
    s.dot(g, 404, 84, 4.5, "paper", "ink", 2)
    s.label(g, 416, 90, "?", color=accent + "Ink", size=21)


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
