"""Photo-based coastal cover. All media is embedded for GitHub's image proxy."""
import base64
import math
from datetime import datetime, timezone
import random
from pathlib import Path


def life_styles():
    return """
@keyframes patrol{
 0%,4%,74%,100%{opacity:0;transform:translate(1265px,673px) scale(.82)}
 5%{opacity:1;transform:translate(1265px,675px) scale(.94)}
 6%,72%{opacity:1;transform:translate(1263px,677px)}
 20%,58%{transform:translate(1098px,662px)}
 29%,49%{transform:translate(991px,656px);opacity:1}
 73%{opacity:1;transform:translate(1265px,675px) scale(.94)}}
@keyframes walk{0%,5%,29%,49%,72%,100%{opacity:0}6%,28%,50%,71%{opacity:1}}
@keyframes stand{0%,5%,29%,49%,72%,100%{opacity:1}6%,28%,50%,71%{opacity:0}}
@keyframes face{0%,44%{transform:scaleX(1)}46%,100%{transform:scaleX(-1)}}
@keyframes stride{from{transform:rotate(-22deg)}to{transform:rotate(22deg)}}
@keyframes bend{0%,44%,100%{transform:rotate(0)}72%{transform:rotate(-24deg)}}
@keyframes bob{50%{transform:translateY(-1px)}}
@keyframes door{0%,3%,9%,69%,78%,100%{opacity:0}4%,7%,71%,76%{opacity:.86}}
.patrol{animation:patrol 34s linear infinite}
.walk{animation:walk 34s linear infinite}
.stand{animation:stand 34s linear infinite}
.facing{animation:face 34s linear infinite}
.door{animation:door 34s linear infinite}
.leg,.arm{animation:stride .39s ease-in-out infinite alternate}
.knee{animation:bend .78s infinite}
.reverse{animation-delay:-.39s}
.step{animation:bob .39s infinite}
@keyframes orbit{from{transform:translate(-32px,43px)}50%{transform:translate(50px,-49px)}to{transform:translate(134px,8px)}}
.orbit{animation:orbit 480s ease-in-out infinite alternate}
.wake .orbit{animation-name:track}
@keyframes track{from{transform:translateX(-32px)}50%{transform:translateX(50px)}to{transform:translateX(134px)}}
@keyframes surge{0%{transform:translate(var(--drift),9px);opacity:0}38%{opacity:.09}63%{opacity:.23}100%{transform:translate(0,-7px);opacity:0}}
.foamline{animation:surge 7s linear infinite}
.rolling{animation:tide 39s ease-in-out infinite}
@keyframes still{0%,27%,51%,100%{opacity:0}29%,49%{opacity:1}}
@keyframes carry{0%,27%,51%,100%{opacity:1}29%,49%{opacity:0}}
.rest{animation:still 34s linear infinite}
.carry{animation:carry 34s linear infinite}
@keyframes pendulum{from{transform:rotate(-19deg)}to{transform:rotate(19deg)}}
.swing{animation:pendulum .39s ease-in-out infinite alternate}
@keyframes lantern{0%,100%{opacity:.74}41%{opacity:1}69%{opacity:.84}}
.wick{animation:lantern 2.7s ease-in-out infinite}
@keyframes swell{0%,100%{opacity:0}10%,83%{opacity:.36}45%{opacity:.93}}
@keyframes breaker{0%{opacity:0;transform:translate(-44px,25px)}45%{opacity:.7}78%{opacity:.84;transform:translate(10px,0)}100%{opacity:0;transform:translate(23px,5px)}}
@keyframes spray{0%,61%,100%{opacity:0;transform:translate(0,0)}66%{opacity:.9}76%{opacity:.73;transform:translate(var(--x),var(--y))}93%{opacity:0;transform:translate(var(--end),7px)}}
@keyframes spindrift{0%,58%,100%{opacity:0;transform:scale(.1)}72%{opacity:.65;transform:scale(1)}92%{opacity:0;transform:translate(28px,8px) scale(1.5,.45)}}
@keyframes fogbank{to{transform:translate(122px,-9px);opacity:.22}}
@keyframes fall{to{transform:translate(-98px,530px)}}
@keyframes tide{0%,65%,100%{opacity:.16}19%,38%{opacity:.96}}
.mist{animation:fogbank 23s ease-in-out infinite alternate}
.snow{animation:fall 13s linear infinite}
.squall{animation:tide 39s ease-in-out infinite}
@media(prefers-reduced-motion:reduce){
 .coastal *{animation:none!important}.patrol,.door,.squall,.foam,.rolling{display:none}
 .coastal .lens,.coastal .surf{opacity:.24}.coastal .ray{opacity:.5}
}
"""


def keeper():
    # Articulated gait follows the grade from the cottage to the fence.
    legs = ''
    for offset in ('', ' reverse'):
        legs += f'''<g class="leg{offset}"><path d="M0 0V7"/>
<g transform="translate(0 7)"><path class="knee{offset}" d="M0 0V7H-2"/></g></g>'''
    hand = '<path stroke="#663713" d="M0 0l1 5-2 5"/><g transform="translate(-1 10)" class="wick"><circle r="11" fill="url(#keeperLight)"/><rect x="-1.6" width="3.2" height="4" fill="#fff1b5"/></g>'
    return f'''<g class="door"><path fill="#ffd796" d="M1259 634h12v39h-12z"/>
<path fill="#ffcf75" opacity=".42" d="M1259 673h12l-36 6h-16z"/></g>
<g class="patrol"><g class="facing">
<ellipse rx="13" ry="2.2" opacity=".55"/>
<g transform="translate(0 -15)" fill="none" stroke="#101725" stroke-width="3.6" stroke-linecap="round">
<g class="stand"><path d="M-1 0l-2 14h-2M1 0l2 14h-1"/></g>
<g class="walk">{legs}</g></g>
<g class="step">
<circle cx="-.8" cy="-29" r="3.5" fill="#ba8362"/>
<path fill="#18212c" d="M-5 -30q1-6 7-2l1 5-3-2v-1z"/>
<path fill="#b96819" stroke="#422817" d="M-3 -27q5-2 7 2l1 13h-10z"/>
<path stroke="#ffda85" d="M-4 -18h8"/>
<g transform="translate(0 -24)" stroke-width="3" stroke-linecap="round" fill="none">
<g class="carry"><g class="swing">{hand}</g></g><g class="rest">{hand}</g></g></g></g></g>'''


def breakers():
    rng = random.Random(24)
    layers = []
    for i, (x, y, period) in enumerate(((550,790,5.7),(879,801,7.3),(1117,818,8.9),(632,795,6.6))):
        parts = []
        for j in range(3):
            foam = []
            for k in range(38):
                u = rng.randrange(-132, 47)
                v = rng.uniform(-3,3) + math.sin(u/19)*3 + u*u*.00055
                foam.append(f'M{u} {v:.1f}q4 -2 {rng.randrange(4,19)} 0l-6 1z')
            parts.append(f'<path opacity="{.3+j*.16:.2f}" d="{"".join(foam)}" style="animation:breaker {period}s linear {-j*.19}s infinite"/>')
        for j in range(7):
            dx, dy = rng.randint(-34,19), -rng.randint(15,84 if i==0 else 62)
            drops = ''.join(f'M{rng.randint(-19,18)} {rng.randint(-13,12)}l1 -2 1 2z' for _ in range(16))
            parts.append(f'<path d="{drops}" style="--x:{dx}px;--y:{dy}px;--end:{dx*2}px;animation:spray {period}s ease-in-out {-j*.048}s infinite"/>')
        parts.append(f'<ellipse cy="-22" rx="46" ry="27" fill="url(#sprayMist)" style="animation:spindrift {period}s ease-out infinite"/>')
        layers.append(f'<g transform="translate({x} {y})" class="foam" fill="#effaff">{"".join(parts)}</g>')
    return '<g class="squall">' + ''.join(layers) + '</g>'


def lunar_details(now):
    # Mean lunation since the Jan 2000 new moon, no external requests.
    elapsed = (now - datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)).total_seconds()
    phase = elapsed / (86400 * 29.530589) % 1
    c = math.cos(math.tau * phase)
    radius = max(.001, abs(44.7*c))
    shade = f'M601 153.3A44.7 44.7 0 0 0 601 242.7A{radius:.3f} 44.7 0 0 {int(c<0)} 601 153.3Z'
    flip = 'translate(1202 0) scale(-1 1)' if phase > .5 else ''
    return f'<path class="terminator" d="{shade}" transform="{flip}" fill="#10233c" opacity=".91"/>'


def moonwake():
    rng = random.Random(478)
    bands = []
    for i in range(7):
        streaks = []
        for _ in range(15):
            y = rng.randint(827,1018)
            x = round(rng.gauss(601,(y-710)*.25))
            length = rng.randint(5,17)*(y-700)//130
            streaks.append(f'M{x} {y}q{length//2} -2 {length} 0q-{length//2} 2 -{length} 0')
        bands.append(f'<path class="surf" fill="#ffedc6" style="animation-duration:{2.3+i*.37:.2f}s;animation-delay:-{i*.53:.2f}s" d="{"".join(streaks)}"/>')
    return '<g class="wake"><g class="orbit">' + ''.join(bands) + '</g></g>'


def swell_lines():
    # Independent foam fronts. Shorter, fainter lines vanish towards the horizon.
    rng = random.Random(127)
    groups = []
    for i in range(11):
        y = 832 + i * 17
        x = rng.randint(180,1250)
        fronts = []
        for j in range(24):
            u = rng.randrange(-195,195)
            v = round(math.sin(u*.033+i)*2.8 + u*u*.00028 + rng.uniform(-1.8,1.8),1)
            length = rng.randint(4,25)
            fronts.append(f'M{u} {v}q{length//2} -2 {length} 0l-7 1z')
        groups.append(f'<g transform="translate({x} {y})"><path class="foamline" style="--drift:{rng.randint(-23,19)}px;animation-duration:{rng.uniform(3.8,7.8):.2f}s;animation-delay:-{rng.random()*7:.2f}s" d="{"".join(fronts)}"/></g>')
    return '<g class="rolling" fill="#dfedf5">' + ''.join(groups) + '</g>'


def atmosphere(dark, month):
    season = (month % 12) // 3
    tint = ['#97caff','#8cc6b3','#ffc066','#e98147'][season]
    rng = random.Random(73)
    snow = []
    for j in range(3):
        flakes = ''.join(f'M{rng.randrange(1550)} {rng.randrange(-530,990)}l1 -1 1 2 -2 1z' for _ in range(105))
        snow.append(f'<path class="snow" opacity="{.32+.16*j}" fill="#fff" style="animation-duration:{16-3*j}s" d="{flakes}"/>')
    moon = ''
    if dark:
        moon = """<defs><clipPath id="disc"><circle cx="601" cy="198" r="44.6"/></clipPath>
<radialGradient id="skyPatch"><stop offset=".6" stop-color="#13263e"/><stop offset="1" stop-opacity="0" stop-color="#14273f"/></radialGradient></defs>
<circle cx="601" cy="198" r="92" fill="url(#skyPatch)"/>
<g class="moon"><g class="orbit"><use href="#shore" clip-path="url(#disc)"/></g></g>"""
        now = datetime.now(timezone.utc)
        c = math.cos(math.tau * ((now.timestamp()-947182440) / (86400*29.530589)))
        moon = moon.replace('</g></g>', lunar_details(now) + '</g></g>')
        moon += moonwake().replace('class="wake"', f'class="wake" opacity="{.5-.5*c:.3f}"')
    return f'''<defs>
<radialGradient id="keeperLight"><stop stop-color="#fffcca"/><stop offset="1" stop-color="#ffb62f" stop-opacity="0"/></radialGradient>
<radialGradient id="sprayMist"><stop stop-color="#fff"/><stop offset="1" stop-color="#dbedff" stop-opacity="0"/></radialGradient>
<radialGradient id="sunset"><stop stop-color="#ffb257"/><stop offset=".46" stop-color="#ff7d44" stop-opacity=".64"/><stop offset="1" stop-color="#f45b52" stop-opacity="0"/></radialGradient>
</defs>{moon}
<rect class="season" width="1536" height="1024" fill="{tint}" opacity=".065"/>
<ellipse class="mist" cx="541" cy="654" rx="415" ry="38" fill="url(#sprayMist)" opacity=".04"/>
<g class="twilight" opacity="0"><rect width="1536" height="1024" fill="#48203e" opacity=".42"/><ellipse cx="344" cy="610" rx="783" ry="435" fill="url(#sunset)"/></g>
{keeper()}{swell_lines()}{breakers()}
<g class="winter" opacity="{.67 if season==0 else 0}">{''.join(snow)}</g>'''



def motion():
    frames = []
    for i in range(65):
        angle = i * math.tau / 64
        depth = math.sin(angle)
        length = math.cos(angle) / (1 - .16 * depth)
        frames.append(f'{i*100/64:.3f}%{{transform:scaleX({length:.4f});opacity:{.65+.30*depth:.3f}}}')
    return life_styles() + '@keyframes sweep{' + ''.join(frames) + '}' + """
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
    parts = [f'<image id="shore" width="1536" height="1024" href="data:image/webp;base64,{data}"/>']
    parts.append(atmosphere(dark, datetime.now(timezone.utc).month))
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
    return '<g class="coastal">' + ''.join(parts) + '</g>'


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

