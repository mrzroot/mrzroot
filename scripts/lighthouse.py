"""Animated lighthouse hero for the profile README: dark (night sea) and light (dawn), wide and mobile.

The beam is drawn side-on: a real rotating lamp seen from the side looks like a cone whose length follows
cos(angle), so the keyframes scale it through cos() and flash the lamp when a beam faces the viewer.
Text is outlined with the repo fonts (bp.T), so it renders the same everywhere. CSS only, no script.
"""
import math
import random

def seascape(dark, mobile):
    """Layered coastal landscape in the profile's native coordinate system."""
    W, H = (600, 660) if mobile else (1000, 420)
    horizon = H - (102 if mobile else 85)
    x, size = (504, 1.16) if mobile else (840, 1.04)
    y = horizon - 30 * size
    sun = 330 if mobile else 693
    rng = random.Random(1984)
    pick = rng.uniform
    out = []
    add = out.append

    def gradient(name, palette, direction="vertical"):
        radial = direction == "radial"
        tag = "radialGradient" if radial else "linearGradient"
        attr = ' x2="0" y2="1"' if direction == "vertical" else ""
        add(f'<{tag} id="{name}"{attr}>')
        for i, value in enumerate(palette.split()):
            col, _, opacity = value.partition("/")
            add(f'<stop offset="{i/(len(palette.split())-1):.3f}" stop-color="#{col}" stop-opacity="{opacity or 1}"/>')
        add(f'</{tag}>')

    def path(d, color, opacity=1, extra=""):
        add(f'<path d="{d}" fill="{color}" opacity="{opacity}" {extra}/>')

    def circle(cx, cy, r, color, opacity=1):
        add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{opacity}"/>')

    add('<defs>')
    gradient("sky", "050918 101b35 233655 52506a d38862" if dark else "f7c98f ffd4a6 ffdcaf ffb47c ff9960")
    gradient("sea", "514965 243754 172540 071321" if dark else "e59a6a d79b75 b28269 685762")
    gradient("mist", "090c17 0c101e/.97 11182a/.93 152338/.76 283248/.06 152338/0" if dark else
             "fff5df fff3dc/.98 fff0d7/.94 fff0d4/.81 ffe4bb/.12 ffe4bb/0", "horizontal")
    gradient("aura", "ffe8ac/.68 ffd695/.23 ffc171/0" if dark else "fffde3 fff7ac/.85 ffd78d/.52 ffd684/0", "radial")
    gradient("halo", "ffffff fff4bd/.87 ffc356/.32 ffa02b/.09 ff9e21/0", "radial")
    gradient("beam", "fff4bb/.93 ffdd87/.32 ffd57d/0" if dark else "fffbce/.88 fff4b4/.48 ffec9e/0", "horizontal")
    gradient("shade", "ecbd85/.1 242342/.38 111633/.85 080e20/.88 7481aa/.48" if dark else
             "ffcc71/.05 c28c61/.08 97482a/.28 713932/.58 351f29/.7", "horizontal")
    gradient("glass", "ffae39 fffcd2 ffffff ffcd54 b14f13", "horizontal")
    gradient("roof", "e09c51 915044 492b32 241c29", "horizontal")
    gradient("wake", "fff9ba/.58 ffcd72/0", "radial")
    add('</defs>')
    add(f'<rect width="{W}" height="{horizon}" fill="url(#sky)"/>')
    if dark:
        for i in range(108):
            u, v = round(pick(W*.22, W)), round(pick(0, horizon*.72))
            circle(u, v, round(pick(.35,1.25),2), "#fff6d3", round(pick(.35,.98),2))
            if i % 14 == 0:
                path(f"M{u} {v-4}l.7 3.3 3.3 .7-3.3 .7-.7 3.3-.7-3.3-3.3-.7 3.3-.7Z", "#fff6da", .9, 'class="spark"')
        mx, my = (478, 155) if mobile else (710, 86)
        circle(mx, my, 93, "url(#aura)", .38)
        path(f"M{mx} {my-22}a22 22 0 1 0 22 30A26 26 0 0 1 {mx} {my-22}", "#fff2ca")
    else:
        sy = horizon - (16 if mobile else 44)
        circle(sun, sy, 179, "url(#aura)")
        circle(sun, sy, 25 if mobile else 34, "#fffee2")
    # Long bands of high cloud move more slowly than the low coastal haze.
    for layer in range(2):
        add(f'<g class="drift" style="animation-duration:{32-layer*11}s">')
        for i in range(12):
            u, v = int(pick(W*.4,W+60)), int(pick(.1,.97)*horizon)
            length, thick = int(pick(35,168)), int(pick(2,11))
            path(f"M{u-length} {v}q{length//2} -2 {length} -{thick}t{length} {thick}q-{length} 4 -{2*length} 0",
                 "#ffba98" if dark else "#fff7d9", round(pick(.03,.12) if dark else pick(.09,.34),2))
        add('</g>')
    for j, col in enumerate(["#77596a","#473e57","#272c42"] if dark else ["#de9261","#bd7356","#844e43"]):
        for right in (False,True):
            start, end = (sun+28+j*72, W+20) if right else (-10,sun-32-j*58)
            if start >= end:
                continue
            d = f"M{start} {horizon}"
            bump = 0
            for u in range(start,end+1,5):
                factor = (u-start)/(end-start)
                bump = .77*bump+pick(-2.5,2.5)
                height = (factor if right else 1-factor)*((70-j*15)+16*math.sin(u*.042+j)+7*math.sin(u*.113))+bump
                d += f"L{u} {horizon-max(0,round(height))}"
            path(d+f"V{horizon}Z", col, .76)
    add(f'<rect width="{W}" height="{horizon}" fill="url(#mist)"/>')
    if not dark:
        for i, (bx, by, k) in enumerate([(0,0,1),(38,-19,.78),(66,-10,.56),(97,9,.46)]):
            add(f'<g transform="translate({W-311+bx if not mobile else 405+bx} {72+by}) scale({k})"><g class="soar" style="animation-delay:-{i*3}s">')
            path("M-13-4Q-5-6 0-1Q6-7 14-4Q5-4 0 2Q-6-4-13-4", "#603e31", .85, f'class="wing" style="animation-delay:-{i*.7}s"')
            add('</g></g>')
    # Small distant lights follow the coast, well behind the tower.
    if dark:
        for i in range(38):
            u = rng.choice([rng.randrange(12,sun-38),rng.randrange(x+45,W)])
            circle(u,horizon-rng.randint(1,4),round(pick(.45,1.1),1),"#ffe6a5",.8)
    add(f'<rect y="{horizon}" width="{W}" height="{H-horizon}" fill="url(#sea)"/>')
    if not dark:
        add(f'<ellipse cx="{sun}" cy="{horizon+30}" rx="82" ry="82" fill="url(#wake)"/>')
    # Short distant ripples merge at the horizon. Crests widen toward the viewer.
    for row in range(22):
        z = row/22
        depth = (H-horizon)*z**1.65
        width = int(9+50*z)
        for layer in range(2):
            segments = []
            for i in range(-45, W+45, width):
                u = i + rng.randint(0,width)
                v = horizon + depth + pick(0,1+3*z)
                length = int(width*pick(.3,1.6))
                a = round(pick(-1,1)*(.3+2*z),1)
                segments.append(f"M{u} {v:.1f}q{length//2} {a} {length} 0q-{length//2} {a+round(.8+z*3,1):.1f} -{length} 0")
            col = ("#ffc8a1" if dark else "#fff4c5") if layer else ("#060f21" if dark else "#784542")
            path("".join(segments),col,round(pick(.05,.22),2),f'class="swell" style="animation-duration:{pick(3,7):.1f}s;animation-delay:-{pick(0,6):.1f}s"')
    for axis in (sun,x):
        if dark and axis == sun:
            continue
        add('<g class="reflection">' if axis == x else '<g>')
        for j in range(8):
            d = ""
            for i in range(13):
                z = pick(.12 if axis == x else 0,1)
                u = round(axis+rng.gauss(0, (6+32*z) * (1 if axis == x else 1.5)))
                v = horizon + round((H-horizon)*z)
                half = int(pick(2,6+z*12))
                d += f"M{u-half} {v}l{half} -1 {half} 1 -{half} {1+int(z)}Z"
            path(d, "#ffdc8e" if axis == x else "#fff9c8",round(pick(.4,.92),2),f'class="glint" style="animation-delay:-{j*.43}s"')
        add('</g>')
    # Local coordinates are measured from the foot of the tower.
    add(f'<g transform="translate({x} {y:.2f}) scale({size})">')
    stone = "#101423" if dark else "#452c2b"
    edge = "#283046" if dark else "#995742"
    trim = "#171522" if dark else "#4a2e28"
    path("M-145 40L-120 28 -109 27 -88 12 -69 11 -47 1 -33 3 -16-4 17-2 33 4 51 3 71 14 82 12 109 26 121 25 151 39Z",stone)
    for i in range(38):
        u = rng.randint(-131,130)
        v = int(abs(u)*.25)+rng.randint(0,7)
        r = rng.randint(5,18)
        path(f"M{u-r} {v+6}l{r} -9 {r} 3 7 11h-{2*r}Z", stone)
        path(f"M{u-r} {v+6}l{r} -9 {r} 3 -{r} 1Z", edge,round(pick(.3,.9),2))
    for i in range(3):
        d = "".join(f"M{rng.randint(-162,150)} {rng.randint(37,46)}q7 -2 {rng.randint(14,35)} 0l-13 1Z" for _ in range(15))
        path(d,"#fbe7be",.55,f'class="glint" style="animation-delay:-{i}s"')
    # The keeper's cottage is partly hidden by the rocks.
    add(f'<g transform="translate(37 0)" fill="{trim}">')
    path("M0 8V-20L13-32 26-20V14Z","#c88855" if dark else "#ffcf86")
    path("M26-20H50V18L26 14Z",edge)
    path("M-4-18L13-35H37L54-18H25L13-30Z",trim)
    path("M31-30V-40H36V-30M10 8V-10H16V9",trim)
    for u in (4,18,31,41):
        path(f"M{u}-14h4v7h-4Z","#ffc16a" if dark else trim)
    add('</g>')
    # Curved masonry bands and asymmetric light across the tapered cylinder.
    add('<defs><clipPath id="shaft"><path d="M-29 0L-18-146H18L29 0Z"/></clipPath></defs>')
    add('<g clip-path="url(#shaft)">')
    path("M-30-148H30V1H-30Z","#fff1cf")
    for v in (-142,-97,-51):
        path(f"M-31 {v}q31 6 62 0v22q-31 6-62 0Z","#c54724")
    for i in range(80):
        u,v = rng.randint(-27,24),rng.randint(-142,-2)
        path(f"M{u} {v}h{rng.randint(2,8)}v1h-5Z","#512d26",.11)
    path("M-30-148H30V1H-30Z","url(#shade)")
    path("M-22-145H22L20-130H-20Z",trim,.35)
    for v in (-109,-64,-27):
        path(f"M-6 {v}v-9a5 5 0 0 1 10 0v9Z",trim)
        path(f"M-4 {v-2}v-7a3 3 0 0 1 6 0v7Z","#ffb558" if dark else "#664638")
        path(f"M-1 {v-1}v-11m-4 6h8","none",1,f'stroke="{trim}" stroke-width="1.4"')
        path(f"M-7 {v}h12v2H-7Z","#b58864")
    add('</g>')
    path("M-31 0v-6h62v6M-7-5v-13q7-8 14 0v13Z",trim)
    path("M-31-148h62v5h-62ZM-27-143l10 10h34l10-10Z",trim)
    path("M-32-149h64v2h-64Z","#ba8053")
    path("M-18-149v-28h36v28Z","url(#glass)")
    add(f'<g stroke="{trim}" fill="none" stroke-width="1.5">')
    for u in (-18,-9,9,18):
        add(f'<path d="M{u}-149v-29"/>')
    add('<path d="M-30-149v-10h60v10M-30-154h60M-25-149v-10M25-149v-10M0-193v-16"/>')
    add('</g>')
    path("M-22-178Q-18-191 0-196Q18-191 22-178Z","url(#roof)")
    path("M-23-179h46v3h-46ZM-4-195h8v-3h-8Z",trim)
    circle(0,-208,2,trim)
    path("M29 8L44 4 63 10 76 9 100 19 108 30 75 23 56 16Z",stone)
    path("M44 4L63 10 76 9 100 19 84 16 67 18Z", edge)
    # Integrate a feathered light cone from overlapping transparent slices.
    add('<g transform="translate(0 -165)">')
    for side in (1,-1):
        add(f'<g transform="scale({side} 1)"><g class="sweep">')
        for i in range(9):
            spread = 40+i*9
            path(f"M0-4L925-{spread}V{spread}L0 4Z","url(#beam)",.083 if dark else .064)
        add('</g></g>')
    circle(0,0,40,"url(#halo)",.53)
    add('<g class="flash">')
    circle(0,0,94,"url(#halo)",.86)
    path("M-75 0L0-2 75 0 0 2Z","#fffad5",.78)
    add('</g>')
    circle(0,0,5,"#fffef1")
    add('</g></g>')
    return "\n".join(out)


def motion():
    sweep, glow = [], []
    for i in range(49):
        c = abs(math.cos(math.pi*i/48))
        p = f"{100*i/48:.3f}%"
        sweep.append(f"{p}{{transform:scaleX({c:.4f});opacity:{.18+.82*c:.3f}}}")
        glow.append(f"{p}{{opacity:{.23+.77*(1-c*c)**10:.3f}}}")
    return ("@keyframes turn{"+"".join(sweep)+"}@keyframes glimmer{"+"".join(glow)+"""}
.sweep{animation:turn 6.5s linear infinite;transform-origin:0 0}
.flash,.reflection{animation:glimmer 6.5s linear infinite}
.reflection{animation-delay:-.04s}
.drift{animation:wind 27s ease-in-out infinite alternate}
@keyframes wind{from{transform:translateX(-24px)}to{transform:translateX(34px)}}
.soar{animation:glide 15s ease-in-out infinite alternate}
@keyframes glide{0%{transform:translate(-32px,12px)}46%{transform:translate(8px,-6px)}100%{transform:translate(67px,6px)}}
.wing{animation:flap 5.1s ease-in-out infinite}
@keyframes flap{0%,62%,82%,100%{transform:scaleY(1)}68%,77%{transform:scaleY(-.63)}72%{transform:scaleY(1.25)}}
.swell{animation:roll 5s ease-in-out infinite alternate}
@keyframes roll{0%{transform:translate(-7px,0)}55%{transform:translate(1px,-1px)}100%{transform:translate(8px,.65px)}}
.glint{animation:ripple 3.6s ease-in-out infinite}
@keyframes ripple{0%,100%{opacity:.08;transform:translate(-3px,0)}34%{opacity:.85;transform:translate(0,-1px)}73%{opacity:.26;transform:translate(3px,1px)}}
.spark,.pulse{animation:twinkle 4s ease-in-out infinite alternate}
@keyframes twinkle{to{opacity:.32}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.flash{opacity:.24}.reflection{opacity:.64}}
""")


def hero(bp, t, theme, data, mobile=False):
    T, F = bp.T, bp.F
    dark = theme == "dark"
    W, H = (600, 660) if mobile else (1000, 420)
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
{text}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{t['line2']}"/>
</svg>'''


def build(bp, data):
    for theme, t in bp.THEMES.items():
        (bp.OUT / f"lighthouse-coast-{theme}.svg").write_text(hero(bp, t, theme, data), encoding="utf-8", newline="\n")
        (bp.OUT / f"lighthouse-coast-m-{theme}.svg").write_text(hero(bp, t, theme, data, mobile=True), encoding="utf-8", newline="\n")
