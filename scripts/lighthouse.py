"""Photo-based coastal cover. All media is embedded for GitHub's image proxy."""
import base64
import math
import random
from pathlib import Path


def motion():
    frames = []
    for i in range(65):
        angle = i * math.tau / 64
        depth = math.sin(angle)
        length = math.cos(angle) / (1 - .16 * depth)
        frames.append(f'{i*100/64:.3f}%{{transform:scaleX({length:.4f});opacity:{.65+.30*depth:.3f}}}')
    return '@keyframes sweep{' + ''.join(frames) + '}' + """
.ray{animation:sweep 10s linear infinite}
.lens{animation:focus 10s linear infinite}
@keyframes focus{0%,19%,31%,100%{opacity:.17}22%,28%{opacity:.35}25%{opacity:.94}75%{opacity:.06}}
@keyframes shimmer{0%,100%{opacity:.04;transform:translate(-3px,1px)}40%{opacity:.74;transform:translate(0,-1px)}72%{opacity:.16;transform:translate(4px,0)}}
.surf{animation:shimmer 4s ease-in-out infinite}
@media(prefers-reduced-motion:reduce){.ray,.lens,.surf{animation:none}.lens,.surf{opacity:.24}.ray{opacity:.5}}
"""


def plate(dark, path):
    data = base64.b64encode(path.read_bytes()).decode()
    rng = random.Random(132)
    parts = [f'<image width="1536" height="1024" href="data:image/webp;base64,{data}"/>']
    if dark:
        parts.append("""<defs>
<linearGradient id="cone"><stop stop-color="#fff6c9" stop-opacity=".76"/><stop offset=".32" stop-color="#ffdc9a" stop-opacity=".32"/><stop offset="1" stop-color="#ffe3b8" stop-opacity="0"/></linearGradient>
<radialGradient id="lamp"><stop stop-color="white"/><stop offset=".12" stop-color="#fffbe6" stop-opacity=".96"/><stop offset=".34" stop-color="#ffe19a" stop-opacity=".48"/><stop offset="1" stop-color="#ffbd65" stop-opacity="0"/></radialGradient>
<filter id="haze" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g transform="translate(1041 284)">
<g class="ray"><path d="M0 -13L1000 -151V138L0 14Z" fill="url(#cone)" filter="url(#haze)"/>
<path d="M0 -7L850 -65V57L0 7Z" fill="url(#cone)" opacity=".45"/></g>
<g class="lens" fill="url(#lamp)"><circle r="158"/><ellipse rx="288" ry="8"/><circle r="46"/></g></g>""")
    for i in range(10):
        lines = []
        for _ in range(9):
            y = rng.randrange(834, 1018)
            x = rng.gauss(rng.choice([510, 1035]), 62 + (y-834)*.35)
            length = rng.uniform(5, 25)*(y-675)/230
            lines.append(f'M{x:.1f} {y}q{length/2:.1f} -2 {length:.1f} 0q{-length/2:.1f} 2 {-length:.1f} 0')
        parts.append(f'<path class="surf" style="animation-duration:{2.6+i*.29:.2f}s;animation-delay:-{i*.71:.2f}s" fill="#fff0cc" d="{"".join(lines)}"/>')
    return ''.join(parts)


def seascape(dark, mobile):
    art = plate(dark, Path(__file__).with_name('night-small.webp' if dark else 'day-small.webp'))
    bg = '#091425' if dark else '#fff4df'
    x, y, width = (0, 478, 600) if mobile else (403, 0, 630)
    axis = 'x2="0" y2="1"' if mobile else 'x2="1" y2="0"'
    end = '.17' if mobile else '.39'
    return f"""<rect width="100%" height="100%" fill="{bg}"/>
<defs><linearGradient id="fade" {axis}><stop stop-color="{bg}"/><stop offset="{end}" stop-color="{bg}" stop-opacity="0"/></linearGradient></defs>
<g transform="translate({x} {y}) scale({width/1536})">{art}<rect x="-5" y="-5" width="1546" height="1034" fill="url(#fade)"/></g>"""


def layout(text, mobile):
    return '<g transform="translate(0 -34) scale(.97)">' + text + '</g>' if mobile else '<g transform="translate(6 10) scale(.92)">' + text + '</g>'


def hero(bp, t, theme, data, mobile=False):
    T, F = bp.T, bp.F
    dark = theme == "dark"
    W, H = (600, 878) if mobile else (1000, 420)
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

    gdefs = "".join(f'<path id="{i}" d="{d}"/>' for i, d in bp.GLYPHS.values())
    bp.GLYPHS.clear()
    alt = "Mohammadreza Zare (محمدرضا زارع), a lighthouse sweeping its beam over a night sea" if dark else \
          "Mohammadreza Zare (محمدرضا زارع), a lighthouse on a dawn sea"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">
<defs>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="22"/></clipPath>
{gdefs}
</defs>
<style>{motion()}</style>
<g clip-path="url(#clip)">
{seascape(dark, mobile)}
{layout(text, mobile)}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{t['line2']}"/>
</svg>'''


def build(bp, data):
    for theme, t in bp.THEMES.items():
        (bp.OUT / f"lighthouse-coast-{theme}.svg").write_text(hero(bp, t, theme, data), encoding="utf-8", newline="\n")
        (bp.OUT / f"lighthouse-coast-m-{theme}.svg").write_text(hero(bp, t, theme, data, mobile=True), encoding="utf-8", newline="\n")

