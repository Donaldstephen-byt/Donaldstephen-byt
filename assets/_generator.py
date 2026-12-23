import math

NS = 'xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'
FONT = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,monospace"

BODY = "M62,0 C54,-13 24,-17 -8,-12 C-28,-8 -40,-3 -48,0 C-40,3 -28,8 -8,12 C24,17 54,13 62,0 Z"

def koi_def(kid, base, p1, p2, fin):
    return f'''
<g id="{kid}">
  <g transform="translate(-46,0)"><g>
    <animateTransform attributeName="transform" type="rotate" values="-16;16;-16" dur="1.2s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1" keyTimes="0;.5;1"/>
    <path d="M4,0 C-10,-8 -24,-22 -46,-18 C-36,-8 -32,-3 -30,0 C-32,3 -36,8 -46,18 C-24,22 -10,8 4,0 Z" fill="{fin}" opacity=".78"/>
    <path d="M-4,0 C-18,-3 -30,-8 -40,-13 M-4,0 L-36,0 M-4,0 C-18,3 -30,8 -40,13" stroke="#fff" stroke-opacity=".25" stroke-width=".7" fill="none"/>
  </g></g>
  <g fill="{fin}" opacity=".8">
    <g transform="translate(34,-10)"><animateTransform attributeName="transform" type="rotate" values="0;-9;0" dur="2.4s" repeatCount="indefinite" additive="sum"/><path d="M0,0 C-6,-12 -18,-20 -27,-18 C-20,-10 -16,-5 -12,0 Z"/></g>
    <g transform="translate(34,10) scale(1,-1)"><animateTransform attributeName="transform" type="rotate" values="0;-9;0" dur="2.4s" repeatCount="indefinite" additive="sum"/><path d="M0,0 C-6,-12 -18,-20 -27,-18 C-20,-10 -16,-5 -12,0 Z"/></g>
    <path d="M-10,-10 C-14,-17 -22,-20 -27,-18 C-22,-13 -18,-10 -14,-8 Z"/>
    <path d="M-10,10 C-14,17 -22,20 -27,18 C-22,13 -18,10 -14,8 Z"/>
  </g>
  <path d="{BODY}" fill="{base}"/>
  <g clip-path="url(#bodyclip)">
    <ellipse cx="34" cy="-3" rx="15" ry="9" fill="{p1}"/>
    <ellipse cx="2" cy="5" rx="17" ry="8" fill="{p2}"/>
    <ellipse cx="-27" cy="-3" rx="12" ry="7" fill="{p1}"/>
    <ellipse cx="14" cy="-9" rx="8" ry="4" fill="{p2}" opacity=".85"/>
    <path d="M-48,0 C-20,-7 20,-9 62,-1" stroke="#fff" stroke-opacity=".35" stroke-width="3" fill="none"/>
    <path d="M-48,0 C-20,6 20,10 62,2" stroke="#000" stroke-opacity=".12" stroke-width="5" fill="none"/>
  </g>
  <circle cx="52" cy="-6" r="2" fill="#0b1020"/><circle cx="52" cy="6" r="2" fill="#0b1020"/>
  <circle cx="52.6" cy="-6.6" r=".6" fill="#fff"/><circle cx="52.6" cy="5.4" r=".6" fill="#fff"/>
  <path d="M62,0 C58,-3 56,-3 54,-2 M62,0 C58,3 56,3 54,2" stroke="#000" stroke-opacity=".25" fill="none" stroke-width=".8"/>
</g>'''

def defs_common():
    return f'''
<clipPath id="bodyclip"><path d="{BODY}"/></clipPath>
<filter id="blur2"><feGaussianBlur stdDeviation="2"/></filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="blur20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="glow" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="water" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#020617"/><stop offset=".38" stop-color="#0b1b45"/><stop offset=".7" stop-color="#1e1b6b"/><stop offset="1" stop-color="#020617"/></linearGradient>
<linearGradient id="shim" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">
  <stop offset="0" stop-color="#f8fafc"/><stop offset=".3" stop-color="#7dd3fc"/><stop offset=".5" stop-color="#fdba74"/><stop offset=".7" stop-color="#a5b4fc"/><stop offset="1" stop-color="#f8fafc"/>
  <animateTransform attributeName="gradientTransform" type="translate" values="-1;1;-1" dur="9s" repeatCount="indefinite"/>
</linearGradient>
<linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7dd3fc" stop-opacity=".22"/><stop offset="1" stop-color="#7dd3fc" stop-opacity="0"/></linearGradient>
<radialGradient id="petal" cx=".5" cy="1" r="1"><stop offset="0" stop-color="#fb7185"/><stop offset="1" stop-color="#fbcfe8"/></radialGradient>
''' + koi_def("koiA", "#f8fafc", "#ef4444", "#f97316", "#fecaca") \
    + koi_def("koiB", "#fb923c", "#f8fafc", "#dc2626", "#fed7aa") \
    + koi_def("koiC", "#e2e8f0", "#f97316", "#1e293b", "#cbd5e1") \
    + koi_def("koiD", "#fde68a", "#f59e0b", "#f8fafc", "#fef3c7")

def swim(kid, path, dur, begin, scale=1, opacity=1, blur=False):
    f = ' filter="url(#blur2)"' if blur else ''
    return f'''<g opacity="{opacity}"{f}><g><animateMotion path="{path}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" rotate="auto" calcMode="spline" keyTimes="0;1" keySplines=".25 .1 .75 .9"/><use xlink:href="#{kid}" transform="scale({scale})"/></g></g>'''

def ripples(pts, color="#7dd3fc"):
    out = []
    for (cx, cy, d, r) in pts:
        for k in range(3):
            out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="2" ry="1" fill="none" stroke="{color}" stroke-width="1.2"><animate attributeName="rx" values="2;{r}" dur="6s" begin="{d + k*2}s" repeatCount="indefinite"/><animate attributeName="ry" values="1;{r*.38:.0f}" dur="6s" begin="{d + k*2}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".6;0" dur="6s" begin="{d + k*2}s" repeatCount="indefinite"/></ellipse>')
    return "\n".join(out)

def lotus(cx, cy, s=1, d=0):
    petals = ""
    for a in (-70, -35, 0, 35, 70):
        petals += f'<ellipse cx="0" cy="-13" rx="5" ry="14" fill="url(#petal)" transform="rotate({a})" opacity=".95"/>'
    return f'''<g transform="translate({cx},{cy}) scale({s})"><g>
<animateTransform attributeName="transform" type="translate" values="0,0;3,-2;0,0;-3,2;0,0" dur="{9+d}s" repeatCount="indefinite"/>
<circle r="34" fill="#0f766e" opacity=".9"/><path d="M0,0 L34,-9 A34,34 0 0 0 28,-19 Z" fill="#020617" opacity=".75"/>
<circle r="34" fill="none" stroke="#5eead4" stroke-opacity=".4"/>
<g transform="translate(-4,2)">{petals}<circle r="4" fill="#fde047"/></g></g></g>'''

def pad(cx, cy, s=1, d=0):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><g><animateTransform attributeName="transform" type="translate" values="0,0;-3,2;0,0;3,-2;0,0" dur="{11+d}s" repeatCount="indefinite"/>
<circle r="26" fill="#115e59" opacity=".85"/><path d="M0,0 L26,8 A26,26 0 0 0 20,-17 Z" fill="#020617" opacity=".7"/><circle r="26" fill="none" stroke="#5eead4" stroke-opacity=".3"/></g></g>'''

def particles(w, h, n, seed=3):
    out = []
    for i in range(n):
        x = (i * 211 + seed * 97) % w
        y = (i * 137 + seed * 53) % h
        r = 1 + (i % 3) * .6
        d = 7 + (i % 5) * 2
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#bae6fd" opacity="0"><animate attributeName="cy" values="{y};{y-60}" dur="{d}s" begin="{-(i%7)}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.7;0" dur="{d}s" begin="{-(i%7)}s" repeatCount="indefinite"/></circle>')
    return "\n".join(out)

def caustics(w, h):
    return f'''<g filter="url(#blur20)" opacity=".55">
<ellipse cx="260" cy="{h*.3}" rx="200" ry="50" fill="#38bdf8" opacity=".30"><animate attributeName="cx" values="200;520;200" dur="22s" repeatCount="indefinite"/></ellipse>
<ellipse cx="{w*.7}" cy="{h*.7}" rx="240" ry="60" fill="#6366f1" opacity=".38"><animate attributeName="cx" values="{w*.8};{w*.45};{w*.8}" dur="28s" repeatCount="indefinite"/></ellipse>
<ellipse cx="{w*.5}" cy="{h*.5}" rx="150" ry="40" fill="#fb923c" opacity=".10"><animate attributeName="opacity" values=".05;.16;.05" dur="8s" repeatCount="indefinite"/></ellipse>
</g>
<g opacity=".7">
<polygon points="180,0 260,0 420,{h} 250,{h}" fill="url(#ray)"><animate attributeName="opacity" values=".2;.8;.2" dur="7s" repeatCount="indefinite"/></polygon>
<polygon points="620,0 680,0 840,{h} 700,{h}" fill="url(#ray)"><animate attributeName="opacity" values=".7;.15;.7" dur="9s" repeatCount="indefinite"/></polygon>
<polygon points="960,0 1020,0 1160,{h} 1030,{h}" fill="url(#ray)"><animate attributeName="opacity" values=".1;.6;.1" dur="11s" repeatCount="indefinite"/></polygon>
</g>'''

def wrap(w, h, inner, title):
    return f'''<svg {NS} width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<title>{title}</title>
<defs>{defs_common()}
<clipPath id="frame"><rect width="{w}" height="{h}" rx="22"/></clipPath></defs>
<g clip-path="url(#frame)">
<rect width="{w}" height="{h}" fill="url(#water)"/>
{inner}
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="22" fill="none" stroke="#38bdf8" stroke-opacity=".18"/>
</svg>'''

# ----------------- BANNER -------------------
def banner():
    lines = ["SOFTWARE ENGINEER", "UI/UX DESIGNER", "MOTION & INTERACTION DESIGNER", "3D VISUAL EXPLORER", "CYBERSECURITY & PENETRATION TESTING", "ENGINEERING THE DIGITAL EXPERIENCE"]
    n = len(lines); e = .025
    tl = ""
    for i, t in enumerate(lines):
        a, b = i / n, (i + 1) / n
        tl += f'<text x="600" y="296" text-anchor="middle" font-family="{MONO}" font-size="20" font-weight="600" fill="#7dd3fc" opacity="0" letter-spacing="3">{t}<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{a:.3f};{a+e:.3f};{b-e:.3f};{b:.3f};1" dur="{n*3}s" repeatCount="indefinite"/></text>\n'
    inner = f'''
{caustics(1200,420)}
{ripples([(180,340,0,110),(960,120,1.5,130),(640,360,3,90),(1060,320,4,100)])}
{swim("koiD","M-160,330 C120,380 260,250 520,320 S900,380 1360,300",52,-6,1.5,.42,True)}
{pad(110,92,1.1,1)}{pad(1090,350,1.3,3)}{pad(1010,60,.7,2)}{lotus(160,330,1,0)}{lotus(1100,70,.9,2)}
{swim("koiB","M1360,90 C1100,40 980,200 760,150 S300,60 -170,170",40,-14,1.9,.95)}
{swim("koiA","M-170,250 C120,120 330,380 600,250 S980,110 1370,230",46,-30,2.3,1)}
{swim("koiC","M1380,360 C1080,300 900,400 600,340 S200,330 -180,370",58,-20,1.4,.8)}
{particles(1200,420,26)}
<g filter="url(#glow)">
<text x="600" y="200" text-anchor="middle" font-family="{FONT}" font-size="76" font-weight="800" letter-spacing="14" fill="url(#shim)">DONALD STEPHEN</text>
</g>
<text x="600" y="248" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="500" letter-spacing="8" fill="#cbd5e1" opacity=".9">DIGITAL LAB</text>
{tl}
<rect x="440" y="318" width="320" height="1.5" fill="#38bdf8" opacity=".35"><animate attributeName="width" values="40;320;40" dur="6s" repeatCount="indefinite"/><animate attributeName="x" values="580;440;580" dur="6s" repeatCount="indefinite"/></rect>
'''
    return wrap(1200, 420, inner, "Donald Stephen - Digital Lab banner with swimming koi")

# ---------------- HEADERS ----------------
def header(num, title, sub, k):
    kids = ["koiA", "koiB", "koiC", "koiD"]
    kid = kids[k % 4]
    inner = f'''
<g filter="url(#blur20)" opacity=".5"><ellipse cx="900" cy="60" rx="260" ry="40" fill="#6366f1" opacity=".5"><animate attributeName="cx" values="700;1000;700" dur="14s" repeatCount="indefinite"/></ellipse></g>
<path d="M0,98 C150,88 300,108 450,98 S750,88 900,98 S1100,108 1200,98" fill="none" stroke="#38bdf8" stroke-opacity=".28" stroke-width="1.2" stroke-dasharray="4 10"><animate attributeName="stroke-dashoffset" values="0;-28" dur="2.5s" repeatCount="indefinite"/></path>
{ripples([(960,100,k*.7,70)])}
{swim(kid,"M-80,100 C160,80 300,118 540,98 S920,82 1280,102",16+k%3*3,-(k*4),.55,.95)}
<text x="42" y="82" font-family="{MONO}" font-size="66" font-weight="800" fill="none" stroke="url(#shim)" stroke-width="1.4" opacity=".85">{num}</text>
<text x="150" y="52" font-family="{FONT}" font-size="30" font-weight="700" letter-spacing="3" fill="#f8fafc">{title}</text>
<text x="152" y="78" font-family="{FONT}" font-size="15" font-weight="400" fill="#94a3b8">{sub}</text>
'''
    return wrap(1200, 120, inner, f"{num} {title}")

# ---------------- PROCESS ----------------
def process():
    steps = ["DESIGN", "PROTOTYPE", "ENGINEER", "ANIMATE", "OPTIMISE", "SECURE"]
    cols = ["#818cf8", "#60a5fa", "#38bdf8", "#c084fc", "#2dd4bf", "#fb923c"]
    xs = [110 + i * 196 for i in range(6)]
    nodes = ""
    for i, (s, x) in enumerate(zip(steps, xs)):
        d = i * 2
        nodes += f'''<g>
<circle cx="{x}" cy="78" r="16" fill="#020617" stroke="{cols[i]}" stroke-width="2"/>
<circle cx="{x}" cy="78" r="16" fill="none" stroke="{cols[i]}" stroke-width="2"><animate attributeName="r" values="16;34" dur="12s" begin="{d}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" dur="12s" begin="{d}s" repeatCount="indefinite"/></circle>
<circle cx="{x}" cy="78" r="5" fill="{cols[i]}"><animate attributeName="r" values="5;8;5" dur="12s" begin="{d}s" repeatCount="indefinite"/></circle>
<text x="{x}" y="132" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="700" letter-spacing="3" fill="#e2e8f0">{s}</text>
<text x="{x}" y="38" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{cols[i]}">0{i+1}</text></g>'''
    path = f"M{xs[0]},78 L{xs[-1]},78"
    inner = f'''
{caustics(1200,160)}
<path d="{path}" stroke="#334155" stroke-width="2" stroke-dasharray="3 8"/>
<path d="{path}" stroke="url(#shim)" stroke-width="2" opacity=".7"/>
{nodes}
{swim("koiA", f"M-60,78 L1260,78", 12, 0, .7, 1)}
'''
    return wrap(1200, 160, inner, "Design, prototype, engineer, animate, optimise, secure")

# ---------------- FOOTER ----------------
def footer():
    inner = f'''
{caustics(1200,240)}
{ripples([(600,120,0,260),(300,190,2,120),(930,70,3,140)])}
{lotus(130,180,.9,1)}{lotus(1080,60,.8,3)}{pad(1000,190,1,2)}{pad(260,50,.8,0)}
{swim("koiA","M600,40 C880,40 940,200 600,200 C260,200 320,40 600,40 Z",30,0,1.8,1)}
{swim("koiB","M600,60 C800,60 820,180 600,180 C380,180 400,60 600,60 Z",24,-9,1.3,.9)}
{swim("koiD","M600,30 C1000,30 1040,210 600,210 C160,210 200,30 600,30 Z",44,-20,1.1,.45,True)}
{particles(1200,240,18,7)}
<g filter="url(#glow)"><text x="600" y="128" text-anchor="middle" font-family="{FONT}" font-size="30" font-weight="800" letter-spacing="6" fill="url(#shim)">DON'T JUST BUILD SOFTWARE.</text></g>
<g filter="url(#glow)"><text x="600" y="168" text-anchor="middle" font-family="{FONT}" font-size="30" font-weight="800" letter-spacing="6" fill="url(#shim)">CREATE EXPERIENCES.</text></g>
'''
    return wrap(1200, 240, inner, "Create experiences - koi pond footer")

def write(name, s):
    open(f"assets/{name}.svg", "w", encoding="utf-8").write(s)

write("banner", banner())
write("process", process())
write("footer", footer())
H = [
 ("01","THE DIGITAL IDENTITY","Engineering meets creativity."),
 ("02","ENGINEERING & CREATIVE DOMAINS","Five disciplines. One creative engineering mindset."),
 ("03","THE TECHNOLOGY ECOSYSTEM","Tools, frameworks and technologies powering my workflow."),
 ("04","THE VISUAL LAB","Where design meets dimension."),
 ("05","MOTION IS PART OF THE EXPERIENCE","Interfaces should feel intentional, not just look good."),
 ("06","GITHUB ENGINEERING ACTIVITY","Code. Contributions. Consistency."),
 ("07","CURRENTLY EVOLVING","Learning across every discipline, all at once."),
 ("08","BEYOND THE CODE","Gaming, Linux, creativity and curiosity."),
 ("09","CONNECT & COLLABORATE","Good ideas deserve great execution."),
]
for i, (n, t, s) in enumerate(H):
    write(f"h{n}", header(n, t, s.replace("&", "&amp;"), i))
