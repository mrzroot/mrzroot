"""One banner family for every project repository (dark + light), in the profile's warm lighthouse style.

    pip install uharfbuzz fonttools pillow
    python scripts/repo_banners.py OUTDIR [slug ...]

Writes OUTDIR/<slug>/mrz-banner-{dark,light}.svg. Names, Persian names and blurbs come from
scripts/repo_catalog.json (the portfolio catalog) and PROJECTS in build_profile.py. Flagships use their
particle emblem; the rest get a particle monogram of their initial. Run by hand: the files are committed
into each repository, so this is not part of the daily profile-cards job.
"""
import json
import random
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_profile as bp  # noqa: E402

CATALOG = json.loads((HERE / "repo_catalog.json").read_text(encoding="utf-8"))
META = {p[0]: p for p in bp.PROJECTS}
WARM = [("#b8470a", "#f2b84b"), ("#c2540a", "#f08a3c"), ("#8a5a08", "#e8a33a"), ("#b8553a", "#e8856a"), ("#a64b17", "#d9822b")]
SKIP = {"printbridge"}  # fork


def monogram(letter):
    """Particle points (0..1) sampled from the glyph of `letter`."""
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype(str(HERE / "fonts" / "Inter-600.ttf"), 260)
    im = Image.new("L", (320, 320), 0)
    ImageDraw.Draw(im).text((160, 160), letter, font=font, fill=255, anchor="mm")
    rng = random.Random(ord(letter))
    pts = [((x + rng.uniform(-2, 2)) / 320, (y + rng.uniform(-2, 2)) / 320)
           for y in range(0, 320, 11) for x in range(0, 320, 11) if im.getpixel((x, y)) > 128]
    return pts


def banner(slug, theme):
    t = bp.THEMES[theme]
    dark = theme == "dark"
    c = CATALOG[slug]
    meta = META.get(slug)
    name = meta[1] if meta else c["name"]
    fa = (meta[2] if meta and meta[2] else "") or c.get("fa", "")
    cl, cd = meta[5] if meta else WARM[zlib.crc32(slug.encode()) % len(WARM)]
    main = cd if dark else cl
    acc = t["accent"]
    rng = random.Random(zlib.crc32(slug.encode()))
    W, H, x0 = 1000, 300, 56
    ex, ey, er = 846, 150, 104            # emblem lens

    # --- text
    kicker = c.get("kicker", ["", ""])[0]
    label = ("M-R-Z · " + kicker).upper()
    while bp.F["mono6"].width(label, 12, 2) > 560:
        label = label.rstrip("…")[:-1].rstrip(" ·-&") + "…"
    size = 60
    while bp.F["inter6"].width(name, size, -1.5) > 600 and size > 36:
        size -= 2
    blurb = c["intro"][0]
    lines = bp.wrap("inter", blurb, 17, 580)
    if len(lines) > 2:
        lines = lines[:2]
        while bp.F["inter"].width(lines[1] + "…", 17) > 580:
            lines[1] = lines[1].rsplit(" ", 1)[0]
        lines[1] = lines[1].rstrip(",;:·—- ") + "…"
    y_fa = 128 + 44
    parts = [
        f'<circle class="pulse" cx="{x0 + 4}" cy="57.8" r="4" fill="{acc}"/>',
        bp.T("mono6", label, 12, x0 + 16, 62, acc, ls=2),
        bp.T("inter6", name, size, x0, 128, t["text"], ls=-1.5),
    ]
    if fa:
        parts.append(bp.T("fa8", fa, 26, x0, y_fa, main))
    ty = (y_fa + 38) if fa else 172
    for i, ln in enumerate(lines):
        parts.append(bp.T("inter", ln, 17, x0, ty + 25 * i, t["text2"]))
    url = f"mrzroot.github.io/{slug}"
    cw = bp.F["mono"].width(url, 11.5) + 24
    cy = H - 42
    parts.append(f'<rect x="{x0}" y="{cy}" width="{cw:.0f}" height="24" rx="12" fill="{t["surface"]}" fill-opacity=".7" stroke="{t["line2"]}"/>'
                 + bp.T("mono", url, 11.5, x0 + 12, cy + 16, t["text3"]))
    parts.append(bp.T("mono", "@mrzroot", 11.5, x0 + cw + 12, cy + 16, t["text3"]))

    # --- emblem particles inside the lens
    pts = bp.PARTICLES.get(slug) or monogram(name[0].upper())
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    w0, h0 = max(xs) - min(xs), max(ys) - min(ys)
    k = (er * 1.25) / max(w0, h0)
    ox = ex - (min(xs) + w0 / 2) * k
    oy = ey - (min(ys) + h0 / 2) * k
    dots = bp.dots_paths(pts, t, rng, [1.3, 1.8, 2.4], [(main, .82), (t["ink"], .18)], ox, oy, k, k, 4)
    wedges = "".join(
        f'<path d="M0 0 L{er:.0f} 0 A{er} {er} 0 0 1 {er * 0.9903:.1f} {er * 0.1392:.1f} Z" transform="rotate({-8 * i})" '
        f'fill="{main}" fill-opacity="{0.30 * (1 - i / 7) ** 1.6:.3f}"/>' for i in range(7))
    lens = (
        f'<circle cx="{ex}" cy="{ey}" r="{er + 40}" fill="url(#lg)"/>'
        f'<circle cx="{ex}" cy="{ey}" r="{er}" fill="{t["surface"]}" fill-opacity="{.55 if dark else .8}" stroke="{t["line2"]}"/>'
        f'<g transform="translate({ex} {ey})"><g class="sweep">{wedges}</g></g>'
        f'<g transform="translate({ex} {ey})"><g class="orbit"><circle r="{er + 18}" fill="none" stroke="{main}" stroke-opacity=".35" stroke-dasharray="2 7"/>'
        f'<circle cx="{er + 18}" r="3.5" fill="{main}"/></g></g>'
        f'{dots}'
    )
    css = (bp.DRIFT_CSS
           + ".sweep{animation:sw 7s linear infinite}@keyframes sw{to{transform:rotate(360deg)}}"
           ".orbit{animation:sw 26s linear infinite reverse}"
           ".pulse{animation:pu 2.2s ease-in-out infinite}@keyframes pu{50%{opacity:.25}}"
           "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    gdefs = "".join(f'<path id="{i}" d="{d}"/>' for i, d in bp.GLYPHS.values())
    bp.GLYPHS.clear()
    alt = f"{name}{' (' + fa + ')' if fa else ''}: {kicker}".replace('"', "'").replace("&", "and")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">
<defs>
<radialGradient id="g" cx=".85" cy=".5" r=".6"><stop offset="0" stop-color="{t['glow']}" stop-opacity="{t['glowA']}"/><stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
<radialGradient id="lg"><stop offset=".6" stop-color="{main}" stop-opacity=".16"/><stop offset="1" stop-color="{main}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{t['dot']}" fill-opacity="{t['dotA']}"/></pattern>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
{gdefs}
</defs>
<style>{css}</style>
<g clip-path="url(#clip)">
<rect width="{W}" height="{H}" fill="{t['bg']}"/>
<rect width="{W}" height="{H}" fill="url(#dots)"/>
<rect width="{W}" height="{H}" fill="url(#g)"/>
{lens}
{"".join(parts)}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="{t['line2']}"/>
</svg>'''


def main():
    out = Path(sys.argv[1])
    slugs = sys.argv[2:] or [s for s in CATALOG if s not in SKIP]
    for slug in slugs:
        d = out / slug
        d.mkdir(parents=True, exist_ok=True)
        for theme in bp.THEMES:
            (d / f"mrz-banner-{theme}.svg").write_text(banner(slug, theme), encoding="utf-8", newline="\n")
    print(len(slugs), "banners in", out)


if __name__ == "__main__":
    main()
