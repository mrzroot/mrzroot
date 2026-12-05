"""Animated lighthouse hero for the profile README: dark (night sea) and light (dawn), wide and mobile.

The beam is drawn side-on: a real rotating lamp seen from the side looks like a cone whose length follows
cos(angle), so the keyframes scale it through cos() and flash the lamp when a beam faces the viewer.
Text is outlined with the repo fonts (bp.T), so it renders the same everywhere. CSS only, no script.
"""
import math
import random

BEAM_S = 9          # seconds per lamp turn


def _beam_keyframes():
    steps = 36
    a, b, f = [], [], []
    for i in range(steps + 1):
        th = 2 * math.pi * i / steps
        p = f"{100 * i / steps:.2f}%"
        c = math.cos(th)
        # beam A points left when c > 0; beam B is 180 degrees behind it
        a.append(f"{p}{{transform:scale({c:.3f},{0.82 + 0.18 * abs(c):.3f});opacity:{0.35 + 0.65 * abs(c):.2f}}}")
        b.append(f"{p}{{transform:scale({-c:.3f},{0.82 + 0.18 * abs(c):.3f});opacity:{0.35 + 0.65 * abs(c):.2f}}}")
        f.append(f"{p}{{opacity:{0.25 + 0.75 * abs(math.sin(th)) ** 8:.2f}}}")
    return ("@keyframes ba{" + "".join(a) + "}@keyframes bb{" + "".join(b) + "}@keyframes fl{" + "".join(f) + "}")


def _wave(w, y, amp, period, ph):
    pts = []
    x = -period
    while x <= w + period:
        pts.append(f"{x:.0f},{y + amp * math.sin(2 * math.pi * x / period + ph):.1f}")
        x += period / 8
    return "M" + " L".join(pts)


def hero(bp, t, theme, data, mobile=False):
    T, F = bp.T, bp.F
    dark = theme == "dark"
    rng = random.Random(1405 + mobile)
    W, H = (600, 660) if mobile else (1000, 420)
    hz = H - (104 if mobile else 92)                      # horizon
    s = 1.18 if mobile else 1.0                           # lighthouse scale
    LX = W - (104 if mobile else 154)
    base = hz - 8 * s
    LY = base - 165 * s                                   # lamp centre

    if dark:
        sky = [("#05060a", 0), ("#0d0b10", .55), ("#24170c", 1)]
        sea = [("#0b0907", 0), ("#050403", 1)]
        beam, lamp, tower, stripe, rock, wave = "#ffd98a", "#ffe9b8", "#eadcc2", "#c4532a", "#0d0a08", "#f2b84b"
        metal = "#6b5038"
        beamA = .26
    else:
        sky = [("#f3e2bc", 0), ("#f9efd9", .6), ("#fff7e6", 1)]
        sea = [("#ead4a6", 0), ("#dcc08a", 1)]
        beam, lamp, tower, stripe, rock, wave = "#e59a1f", "#fff2c8", "#fffaf0", "#b8470a", "#4a3826", "#8a5a08"
        metal = rock
        beamA = .30

    def grad(id_, stops, x2="0", y2="1"):
        st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for c, o in stops)
        return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>'

    # ---- sky life: stars at night, gulls at dawn
    life = ""
    if dark:
        for g in range(3):
            cs = "".join(f'<circle cx="{rng.random() * W:.0f}" cy="{rng.random() * (hz - 30):.0f}" r="{0.5 + rng.random() * 1.1:.1f}"/>'
                         for _ in range(34 if mobile else 46))
            life += f'<g class="tw{g}" fill="#f6ecd9" fill-opacity="{0.45 + 0.18 * g:.2f}">{cs}</g>'
        life += f'<path class="shoot" d="M{W * (.62 if mobile else .18):.0f} {28 if mobile else 40} l90 34" stroke="#ffe9b8" stroke-width="1.4" stroke-linecap="round" fill="none"/>'
    else:
        life += f'<rect width="{W}" height="{hz}" fill="url(#dots)"/>'
        for i in range(3):
            x, y, k = W * ((.78 if mobile else .64) + .06 * i), (236 if mobile else 52) + (20 if mobile else 22) * i, 1 - .18 * i
            life += (f'<path class="gull g{i}" d="M{x:.0f} {y} q{6 * k:.1f} {-6 * k:.1f} {12 * k:.1f} 0 q{6 * k:.1f} {-6 * k:.1f} {12 * k:.1f} 0" '
                     f'stroke="{t["text3"]}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')

    # ---- beams (behind the text and the tower)
    L = W + 200
    cone = f'<polygon points="0,-5 {-L},-{150 * s:.0f} {-L},{150 * s:.0f} 0,5" fill="url(#bg)"/>'
    beams = (f'<g transform="translate({LX} {LY:.0f})" style="mix-blend-mode:{"screen" if dark else "multiply"}">'
             f'<g class="ba">{cone}</g><g class="bb">{cone}</g></g>')

    # ---- sea
    waves = ""
    rows = 5
    for i in range(rows):
        y = hz + 10 + i * (H - hz - 14) / rows
        per = 60 + 26 * i
        waves += (f'<path class="wv" style="animation-duration:{14 - 2 * i}s;--p:{-per}px" d="{_wave(W, y, 1.2 + .5 * i, per, i)}" '
                  f'stroke="{wave}" stroke-opacity="{.10 + .05 * i:.2f}" stroke-width="{1 + .2 * i:.1f}" fill="none"/>')
    glint = "".join(
        f'<line class="gl" style="animation-delay:{-rng.random() * 3:.2f}s" x1="{LX + (rng.random() - .5) * (14 + 9 * k):.0f}" '
        f'x2="{LX + (rng.random() - .5) * (14 + 9 * k) + 10 + 3 * k:.0f}" y1="{hz + 6 + 7 * k}" y2="{hz + 6 + 7 * k}"/>'
        for k in range(int((H - hz - 12) / 7)))
    glint = f'<g stroke="{beam}" stroke-width="2" stroke-linecap="round" stroke-opacity=".55">{glint}</g>'

    # ---- the lighthouse
    def X(dx): return LX + dx * s
    def Y(dy): return base - dy * s
    tw = f"{X(-28):.1f},{Y(0):.1f} {X(28):.1f},{Y(0):.1f} {X(18):.1f},{Y(140):.1f} {X(-18):.1f},{Y(140):.1f}"
    bands = "".join(f'<rect x="{X(-40):.0f}" y="{Y(y1):.1f}" width="{80 * s:.0f}" height="{(y1 - y0) * s:.1f}" fill="{stripe}"/>'
                    for y0, y1 in ((22, 44), (70, 92), (116, 132)))
    rocks = (f'<path d="M{X(-80):.0f} {hz + 3} Q{X(-64):.0f} {Y(14):.0f} {X(-40):.0f} {Y(6):.0f} Q{X(-30):.0f} {Y(16):.0f} {X(-6):.0f} {Y(8):.0f} '
             f'Q{X(14):.0f} {Y(18):.0f} {X(34):.0f} {Y(6):.0f} Q{X(58):.0f} {Y(12):.0f} {X(84):.0f} {hz + 3} Z" fill="{rock}"/>')
    house = (
        f'<clipPath id="tc"><polygon points="{tw}"/></clipPath>'
        f'{rocks}'
        f'<polygon points="{tw}" fill="{tower}"/>'
        f'<g clip-path="url(#tc)">{bands}<rect x="{X(0):.1f}" y="{Y(140):.1f}" width="{30 * s:.0f}" height="{140 * s:.0f}" fill="#000" fill-opacity="{.32 if dark else .10}"/>'
        f'<rect x="{X(-5):.1f}" y="{Y(58):.1f}" width="{10 * s:.1f}" height="{14 * s:.1f}" rx="{5 * s:.1f}" fill="{rock}" fill-opacity=".75"/></g>'
        f'<rect x="{X(-30):.1f}" y="{Y(148):.1f}" width="{60 * s:.1f}" height="{8 * s:.1f}" rx="2" fill="{metal}"/>'
        f'<path d="M{X(-26):.1f} {Y(148):.1f} v{-9 * s:.1f} M{X(26):.1f} {Y(148):.1f} v{-9 * s:.1f} M{X(-26):.1f} {Y(157):.1f} H{X(26):.1f}" stroke="{metal}" stroke-width="1.6"/>'
        f'<rect x="{X(-16):.1f}" y="{Y(178):.1f}" width="{32 * s:.1f}" height="{30 * s:.1f}" fill="url(#gl)" stroke="{metal}" stroke-width="2"/>'
        f'<path d="M{X(0):.1f} {Y(178):.1f} v{30 * s:.1f}" stroke="{metal}" stroke-width="1.4" stroke-opacity=".6"/>'
        f'<polygon points="{X(-22):.1f},{Y(178):.1f} {X(0):.1f},{Y(202):.1f} {X(22):.1f},{Y(178):.1f}" fill="{metal}"/>'
        f'<path d="M{X(0):.1f} {Y(202):.1f} v{-12 * s:.1f}" stroke="{metal}" stroke-width="2" stroke-linecap="round"/>'
        f'<circle cx="{X(0):.1f}" cy="{Y(215):.1f}" r="{2.4 * s:.1f}" fill="{metal}"/>'
    )
    flare = (f'<g transform="translate({LX} {LY:.0f})"><circle r="{70 * s:.0f}" fill="url(#halo)"/>'
             f'<g class="fl"><circle r="{120 * s:.0f}" fill="url(#halo)"/>'
             f'<path d="M-{90 * s:.0f} 0 H{90 * s:.0f} M0 -{48 * s:.0f} V{48 * s:.0f}" stroke="{lamp}" stroke-width="1.2" stroke-opacity=".7" stroke-linecap="round"/></g>'
             f'<circle r="{5 * s:.1f}" fill="{lamp}"/></g>')

    # ---- text
    acc, n_proj, n_rel = t["accent"], len(data.get("own") or []) or 50, data.get("total_releases") or 0
    x0 = 36 if mobile else 56
    chips_txt = [f"{n_proj} open-source projects", f"{n_rel} releases", "Mashhad · M.Sc.", "mrzroot.github.io"]
    if mobile:
        txt = [
            (T("mono6", "M-R-Z · LIGHTHOUSE · @MRZROOT", 15, x0 + 18, 74, acc, ls=2), .1),
            (T("inter6", "Mohammadreza", 60, x0, 150, t["text"], ls=-1.6), .25),
            (T("inter6", "Zare", 60, x0, 214, t["text"], ls=-1.6), .35),
            (T("fa8", "محمدرضا زارع", 38, x0, 272, acc), .45),
        ]
        y = 318
        for i, ln in enumerate(bp.wrap("inter", "Open-source tools for AI coding agents, developers in Iran and the Persian web.", 26, 400)):
            txt.append((T("inter", ln, 26, x0, y, t["text2"]), .55 + .05 * i)); y += 36
        cy, cx, chips = y + 14, x0, ""
        for i, c in enumerate(chips_txt):
            w = F["mono"].width(c, 16) + 28
            if cx + w > x0 + 410:
                cx, cy = x0, cy + 46
            chips += (f'<g><rect x="{cx:.0f}" y="{cy}" width="{w:.0f}" height="36" rx="18" fill="{t["surface"]}" fill-opacity=".72" stroke="{t["line2"]}"/>'
                      + T("mono", c, 16, cx + 14, cy + 23.5, t["text2"]) + "</g>")
            cx += w + 10
    else:
        txt = [
            (T("mono6", "M-R-Z · LIGHTHOUSE · @MRZROOT", 12, x0 + 16, 78, acc, ls=2), .1),
            (T("inter6", "Mohammadreza Zare", 56, x0, 148, t["text"], ls=-1.6), .25),
            (T("fa8", "محمدرضا زارع", 34, x0, 200, acc), .4),
            (T("inter", "Open-source tools for AI coding agents, developers in Iran", 18, x0, 244, t["text2"]), .55),
            (T("inter", "and the Persian web. Every one with a live site, docs and tests.", 18, x0, 270, t["text2"]), .62),
        ]
        cx, chips = x0, ""
        for i, c in enumerate(chips_txt):
            w = F["mono"].width(c, 12) + 24
            chips += (f'<g><rect x="{cx:.0f}" y="290" width="{w:.0f}" height="28" rx="14" fill="{t["surface"]}" fill-opacity=".72" stroke="{t["line2"]}"/>'
                      + T("mono", c, 12, cx + 12, 308.5, t["text2"]) + "</g>")
            cx += w + 10
    dot_y = 74 - 5.2 if mobile else 78 - 4.2
    text = (f'<circle class="pulse" cx="{x0 + 4}" cy="{dot_y:.1f}" r="4" fill="{acc}"/>'
            + "".join(g for g, _ in txt) + chips)

    css = (
        f".ba,.bb{{animation:ba {BEAM_S}s linear infinite}}.bb{{animation-name:bb}}.fl{{animation:fl {BEAM_S}s linear infinite}}"
        + _beam_keyframes()
        + ".wv{animation:wv linear infinite}@keyframes wv{to{transform:translateX(var(--p))}}"
        ".gl{animation:gl 2.6s ease-in-out infinite alternate}@keyframes gl{from{stroke-opacity:.08}}"
        ".tw0{animation:tw 3.1s ease-in-out infinite alternate}.tw1{animation:tw 4.3s ease-in-out -1s infinite alternate}"
        ".tw2{animation:tw 5.7s ease-in-out -2s infinite alternate}@keyframes tw{to{opacity:.25}}"
        ".shoot{stroke-dasharray:0 200;animation:sh 11s ease-in 4s infinite}"
        "@keyframes sh{0%{stroke-dasharray:0 200;stroke-dashoffset:0;opacity:1}6%{stroke-dasharray:60 200;stroke-dashoffset:-40;opacity:1}"
        "10%,100%{stroke-dasharray:0 200;stroke-dashoffset:-100;opacity:0}}"
        ".gull{animation:gu 7s ease-in-out infinite alternate}.g1{animation-duration:9s}.g2{animation-duration:11s}"
        "@keyframes gu{to{transform:translate(28px,-8px)}}"
        ""
        ".pulse{animation:pu 2.2s ease-in-out infinite}@keyframes pu{50%{opacity:.25}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.bb{opacity:.5}}"
    )
    gdefs = "".join(f'<path id="{i}" d="{d}"/>' for i, d in bp.GLYPHS.values())
    bp.GLYPHS.clear()
    alt = "Mohammadreza Zare (محمدرضا زارع), a lighthouse sweeping its beam over a night sea" if dark else \
          "Mohammadreza Zare (محمدرضا زارع), a lighthouse on a dawn sea"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">
<defs>
{grad("sky", sky)}{grad("sea", sea)}
<linearGradient id="bg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{-L}" y2="0"><stop offset="0" stop-color="{beam}" stop-opacity="{beamA * 2.4:.2f}"/><stop offset=".35" stop-color="{beam}" stop-opacity="{beamA:.2f}"/><stop offset="1" stop-color="{beam}" stop-opacity="0"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{lamp}" stop-opacity=".9"/><stop offset=".25" stop-color="{beam}" stop-opacity=".35"/><stop offset="1" stop-color="{beam}" stop-opacity="0"/></radialGradient>
<radialGradient id="hz" cx="{LX / W:.3f}" cy="1" r=".55"><stop offset="0" stop-color="{t['glow']}" stop-opacity="{.26 if dark else .22}"/><stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
<linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lamp}"/><stop offset="1" stop-color="{beam}"/></linearGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{t['dot']}" fill-opacity="{t['dotA'] * 1.6:.3f}"/></pattern>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="22"/></clipPath>
{gdefs}
</defs>
<style>{css}</style>
<g clip-path="url(#clip)">
<rect width="{W}" height="{hz}" fill="url(#sky)"/>
<rect y="{hz - 240}" width="{W}" height="240" fill="url(#hz)"/>
{life}
{beams}
<rect y="{hz}" width="{W}" height="{H - hz}" fill="url(#sea)"/>
<path d="M0 {hz} H{W}" stroke="{t['glow']}" stroke-opacity="{.35 if dark else .45}"/>
{waves}{glint}
{house}
{flare}
{text}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{t['line2']}"/>
</svg>'''


def build(bp, data):
    for theme, t in bp.THEMES.items():
        (bp.OUT / f"lighthouse-{theme}.svg").write_text(hero(bp, t, theme, data), encoding="utf-8", newline="\n")
        (bp.OUT / f"lighthouse-m-{theme}.svg").write_text(hero(bp, t, theme, data, mobile=True), encoding="utf-8", newline="\n")
