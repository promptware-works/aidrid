"""Render the Aidrid two-layer model as a 3D-looking SVG."""
import math, sys
from html import escape

OUT = sys.argv[1]
W, H = 1800, 1452
CX, CY1, CY2 = 820, 340, 850
DRX, DRY, T = 600, 185, 22            # disc radii, slab thickness
RRX, RRY = 510, 140                   # ring of roles
SRX, SRY = 165, 50                    # space ellipses
XRX, XRY = 205, 64                    # Exchange Space platter (channels)
GX, GW, GCAP = 672, 62, 9             # exchange gateway pillar
CW, CAP = 150, 18                     # cylinder width, cap radius
ROLES = [("pm", 180), ("re", 215), ("uxui", 245), ("arch", 310), ("dev", 0), ("qa", 35), ("sec", 65), ("coordinator", 285)]
MORE, ABSENT = 125, {"uxui"}
FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"

out = []
def a(x): out.append(x)
def ring(cy, deg):
    r = math.radians(deg)
    return CX + RRX * math.cos(r), cy - RRY * math.sin(r)
def scale(y, cy): return 1 + 0.16 * (y - cy) / RRY          # perspective: front larger
def text(x, y, s, size=16, weight="normal", fill="#1f2933", anchor="middle", style="", halo=False):
    if halo:
        style += ' stroke="#ffffff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' 
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
      f'fill="{fill}" text-anchor="{anchor}" {style}>{s}</text>')
def to_space(x, y, cy, pad, rx=SRX, ry=SRY):
    """Point on the space ellipse towards (x, y), and the start point pad px away from the node."""
    dx, dy = x - CX, y - cy
    t = 1 / math.sqrt((dx / rx) ** 2 + (dy / ry) ** 2)
    ex, ey = CX + dx * t, cy + dy * t
    L = math.hypot(dx, dy)
    return (x - dx / L * pad, y - dy / L * pad), (ex, ey)

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a("""<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#f3f5f8"/></linearGradient>
  <radialGradient id="discH" cx="0.45" cy="0.35" r="0.75"><stop offset="0" stop-color="#f1f8ee"/><stop offset="1" stop-color="#bcdcb1"/></radialGradient>
  <radialGradient id="discA" cx="0.45" cy="0.35" r="0.75"><stop offset="0" stop-color="#fdf0ef"/><stop offset="1" stop-color="#efb7b2"/></radialGradient>
  <linearGradient id="slabH" x1="0" x2="1"><stop offset="0" stop-color="#7fae72"/><stop offset="0.45" stop-color="#a9cf9c"/><stop offset="1" stop-color="#6f9e63"/></linearGradient>
  <linearGradient id="slabA" x1="0" x2="1"><stop offset="0" stop-color="#bf7f7a"/><stop offset="0.45" stop-color="#e2aaa5"/><stop offset="1" stop-color="#ad6d68"/></linearGradient>
  <radialGradient id="spaceH" cx="0.5" cy="0.35" r="0.7"><stop offset="0" stop-color="#f4fbf2"/><stop offset="1" stop-color="#a8d39b"/></radialGradient>
  <radialGradient id="spaceA" cx="0.5" cy="0.35" r="0.7"><stop offset="0" stop-color="#fff5f4"/><stop offset="1" stop-color="#f0a9a3"/></radialGradient>
  <linearGradient id="cyl" x1="0" x2="1"><stop offset="0" stop-color="#8eaee0"/><stop offset="0.35" stop-color="#e9f1fd"/><stop offset="1" stop-color="#7d9fd6"/></linearGradient>
  <linearGradient id="cap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f8fe"/><stop offset="1" stop-color="#c7d8f3"/></linearGradient>
  <radialGradient id="person" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="#e3f3de"/><stop offset="1" stop-color="#7fb870"/></radialGradient>
  <filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter>
  <filter id="drop" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="2.2" flood-color="#000" flood-opacity="0.22"/></filter>
  <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2b2b2b"/></marker>
  <marker id="ahs" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="#2b2b2b"/></marker>
  <marker id="bh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#4f74b8"/></marker>
  <marker id="bhs" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="#4f74b8"/></marker>
  <marker id="gh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#9aa1a8"/></marker>
  <marker id="ghs" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="#9aa1a8"/></marker>
  <marker id="oh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c98a2b"/></marker>
  <marker id="ohs" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="#c98a2b"/></marker>
  <linearGradient id="gw" x1="0" x2="1"><stop offset="0" stop-color="#e3b36a"/><stop offset="0.35" stop-color="#fff3dc"/><stop offset="1" stop-color="#d49c45"/></linearGradient>
  <linearGradient id="gwcap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff8ea"/><stop offset="1" stop-color="#f1d3a1"/></linearGradient>
</defs>""")
a(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')

# titles
text(40, 58, "Aidrid — two-layer model", 30, "bold", anchor="start")
text(40, 90, "concept 2.1 · 3D view: channels of the Exchange Space, exchange gateway, coordinator and dispatcher", 17, fill="#52606d", anchor="start")
text(40, 140, "HUMAN LAYER", 15, "bold", "#3f7a33", "start", 'letter-spacing="2"')
text(40, 161, "roles and responsibilities — any role may be absent", 14, fill="#52606d", anchor="start")

def disc(cy, surf, slab, stroke, opacity):
    a(f'<path d="M{CX-DRX},{cy} A{DRX},{DRY} 0 0 0 {CX+DRX},{cy} L{CX+DRX},{cy+T} A{DRX},{DRY} 0 0 1 {CX-DRX},{cy+T} Z" '
      f'fill="url(#{slab})" stroke="{stroke}" stroke-width="1.2" opacity="{min(1, opacity + 0.15)}"/>')
    a(f'<ellipse cx="{CX}" cy="{cy}" rx="{DRX}" ry="{DRY}" fill="url(#{surf})" stroke="{stroke}" stroke-width="1.5" opacity="{opacity}"/>')
    a(f'<ellipse cx="{CX}" cy="{cy}" rx="{DRX-6}" ry="{DRY-4}" fill="none" stroke="#ffffff" stroke-opacity="0.55" stroke-width="2"/>')

def space(cy, grad, stroke, label, sub=""):
    a(f'<ellipse cx="{CX}" cy="{cy}" rx="{SRX}" ry="{SRY}" fill="url(#{grad})" stroke="{stroke}" stroke-width="2" filter="url(#drop)"/>')
    text(CX, cy + (0 if sub else 7), label, 21, "bold")
    if sub:
        text(CX, cy + 20, sub, 14, fill="#52606d", style='font-style="italic"')

def channels(cy):
    P = lambda t: (CX + XRX * math.cos(math.radians(t)), cy - XRY * math.sin(math.radians(t)))
    a(f'<path d="M{CX-XRX},{cy} A{XRX},{XRY} 0 0 0 {CX+XRX},{cy} L{CX+XRX},{cy+9} A{XRX},{XRY} 0 0 1 {CX-XRX},{cy+9} Z" fill="#86b779" stroke="#6f9e63" stroke-width="1"/>')
    a(f'<ellipse cx="{CX}" cy="{cy}" rx="{XRX}" ry="{XRY}" fill="#d5e8d4" filter="url(#drop)"/>')
    for label, t1, t2, col in (("tickets", 225, 315, "#cfe8c5"), ("chat", 135, 225, "#bde0b1"),
                               ("wiki", 45, 135, "#e2f2dc"), ("• • •", -45, 45, "#d3ebca")):
        (x1, y1), (x2, y2) = P(t1), P(t2)
        a(f'<path d="M{CX},{cy} L{x1:.1f},{y1:.1f} A{XRX},{XRY} 0 0 0 {x2:.1f},{y2:.1f} Z" fill="{col}" stroke="#ffffff" stroke-width="2.5"/>')
        tm = math.radians((t1 + t2) / 2)
        text(CX + 0.6 * XRX * math.cos(tm), cy - 0.6 * XRY * math.sin(tm) + 5, label, 15, "bold", "#2f5d25")
    a(f'<ellipse cx="{CX}" cy="{cy}" rx="{XRX}" ry="{XRY}" fill="none" stroke="#82b366" stroke-width="2"/>')
    text(CX - 70, cy - XRY - 14, "Exchange Space — channels", 19, "bold", halo=True)

def spokes(cy, nodes, pads):
    for name, deg in ROLES:
        x, y = ring(cy, deg)
        (sx, sy), (ex, ey) = to_space(x, y, cy, pads(name, y), *((XRX, XRY) if cy == CY1 else (SRX, SRY)))
        grey = name in ABSENT and cy == CY1
        col, m = ("#9aa1a8", "gh") if grey else ("#2b2b2b", "ah")
        dash = ' stroke-dasharray="5 5"' if grey else ""
        a(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="1.6"{dash} '
          f'marker-start="url(#{m}s)" marker-end="url(#{m})"/>')

def more(cy):
    x, y = ring(cy, MORE)
    text(x, y + 6, "• • • •", 18, "bold", "#52606d")

# ---- bottom disc (AI layer)
a(f'<ellipse cx="{CX+20}" cy="{CY2+T+40}" rx="{DRX-20}" ry="{DRY-30}" fill="#1f2933" opacity="0.18" filter="url(#soft)"/>')
disc(CY2, "discA", "slabA", "#b85450", 0.95)
pill = lambda name, y: (max(48, 5.6 * len(name)) * scale(y, CY2), 20 * scale(y, CY2))
def pill_pad(n, y):
    x, _ = ring(CY2, dict(ROLES)[n]); hw, hh = pill(n, y)
    dx, dy = CX - x, CY2 - y; L = math.hypot(dx, dy); ux, uy = abs(dx) / L, abs(dy) / L
    return min(hw / ux if ux > 1e-6 else 1e9, hh / uy if uy > 1e-6 else 1e9) + 4
spokes(CY2, None, pill_pad)
space(CY2, "spaceA", "#b85450", "Routing Space", "dispatcher")
more(CY2)
DASHED = ' stroke-dasharray="6 4"'
for name, deg in ROLES:
    x, y = ring(CY2, deg)
    hw, hh = pill(name, y)
    a(f'<rect x="{x-hw:.1f}" y="{y-hh:.1f}" width="{2*hw:.1f}" height="{2*hh:.1f}" rx="{hh:.1f}" fill="#ffffff" '
      f'stroke="{"#7b5ea7" if name == "coordinator" else "#b85450"}" stroke-width="{2.4 if name == "coordinator" else 1.8}"'
      f'{"" if name == "coordinator" else DASHED} filter="url(#drop)"/>')
    text(x, y + 6 * scale(y, CY2), name, 17 * scale(y, CY2), "bold", "#4b347a" if name == "coordinator" else "#1f2933")

# ---- layer boundary and AI label
SEP = 600
text(40, SEP + 30, "AI LAYER", 15, "bold", "#a2463f", "start", 'letter-spacing="2"')
text(40, SEP + 51, "agents · skills · plugins · clusters", 14, fill="#52606d", anchor="start")
text(40, SEP + 70, "— covers every discipline", 14, fill="#52606d", anchor="start")

# ---- review lines (under the top disc, so the disc hides their upper part)
for name, deg in ROLES:
    x, y1 = ring(CY1, deg)
    _, y2 = ring(CY2, deg)
    r = 24 * scale(y1, CY1)
    hh = pill(name, y2)[1]
    absent = name in ABSENT
    col = "#9aa1a8" if absent else "#4f74b8"
    m = "gh" if absent else "bh"
    a(f'<line x1="{x:.1f}" y1="{y1 + r + 26:.1f}" x2="{x:.1f}" y2="{y2 - hh - 3:.1f}" stroke="{col}" stroke-width="2.6" '
      f'stroke-dasharray="9 7" marker-start="url(#{m}s)" marker-end="url(#{m})"/>')

# ---- source of truth (cylinder)
ct, cb = CY1 + XRY + 70, CY2 - SRY - 92
a(f'<path d="M{CX-CW/2},{ct} L{CX-CW/2},{cb} A{CW/2},{CAP} 0 0 0 {CX+CW/2},{cb} L{CX+CW/2},{ct} Z" fill="url(#cyl)" '
  f'stroke="#5f84c4" stroke-width="1.6" filter="url(#drop)"/>')
a(f'<ellipse cx="{CX}" cy="{ct}" rx="{CW/2}" ry="{CAP}" fill="url(#cap)" stroke="#5f84c4" stroke-width="1.6"/>')
mid = (ct + cb) / 2 + 40
text(CX, mid - 34, "Source of truth", 17, "bold")
text(CX, mid - 12, "shared medium", 14, fill="#334e68")
text(CX, mid + 7, "git repository", 14, fill="#334e68")
text(CX, mid + 34, "working → review", 13, fill="#334e68", style='font-style="italic"')
text(CX, mid + 51, "→ accepted", 13, fill="#334e68", style='font-style="italic"')
dot = 'stroke="#4f74b8" stroke-width="3" stroke-linecap="round" stroke-dasharray="0.1 7" marker-start="url(#bhs)" marker-end="url(#bh)"'
a(f'<line x1="{CX}" y1="{CY1+XRY+8}" x2="{CX}" y2="{ct-CAP-6}" {dot}/>')
a(f'<line x1="{CX}" y1="{cb+CAP+6}" x2="{CX}" y2="{CY2-SRY-8}" {dot}/>')

# ---- exchange gateway (pillar)
gt, gb = ct + 6, cb
a(f'<path d="M{GX-GW/2},{gt} L{GX-GW/2},{gb} A{GW/2},{GCAP} 0 0 0 {GX+GW/2},{gb} L{GX+GW/2},{gt} Z" fill="url(#gw)" '
  f'stroke="#c98a2b" stroke-width="1.5" filter="url(#drop)"/>')
a(f'<ellipse cx="{GX}" cy="{gt}" rx="{GW/2}" ry="{GCAP}" fill="url(#gwcap)" stroke="#c98a2b" stroke-width="1.5"/>')
gm = (gt + gb) / 2 + 40
text(GX + 5, gm, "Exchange gateway", 15, "bold", "#7a4f10", style=f'transform="rotate(-90 {GX} {gm})"')
odot = 'stroke="#c98a2b" stroke-width="3" stroke-linecap="round" stroke-dasharray="0.1 7" marker-start="url(#ohs)" marker-end="url(#oh)"'
ytop = CY1 + XRY * math.sqrt(1 - ((GX - CX) / XRX) ** 2)
a(f'<line x1="{GX}" y1="{ytop+8:.1f}" x2="{GX}" y2="{gt-GCAP-6}" {odot}/>')
ybot = CY2 - SRY * math.sqrt(1 - ((GX - CX) / SRX) ** 2)
a(f'<line x1="{GX}" y1="{gb+GCAP+6}" x2="{GX}" y2="{ybot-8:.1f}" {odot}/>')

# ---- top disc (human layer), translucent
disc(CY1, "discH", "slabH", "#82b366", 0.78)
spokes(CY1, None, lambda n, y: 24 * scale(y, CY1) + 4)
channels(CY1)
more(CY1)
for name, deg in ROLES:
    x, y = ring(CY1, deg)
    s = scale(y, CY1)
    r = 24 * s
    absent = name in ABSENT
    g = f'<g transform="translate({x:.1f},{y:.1f})" opacity="{0.55 if absent else 1}">'
    fill = "#eef0f2" if absent else "url(#person)"
    stroke = "#9aa1a8" if absent else "#5e9a50"
    dash = ' stroke-dasharray="4 3"' if absent else ""
    g += f'<circle r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="2"{dash} filter="url(#drop)"/>'
    pc = "#9aa1a8" if absent else "#ffffff"
    g += f'<circle cy="{-0.27*r:.1f}" r="{0.27*r:.1f}" fill="{pc}"/>'
    g += (f'<path d="M{-0.52*r:.1f},{0.6*r:.1f} Q{-0.52*r:.1f},{0.08*r:.1f} 0,{0.08*r:.1f} Q{0.52*r:.1f},{0.08*r:.1f} '
          f'{0.52*r:.1f},{0.6*r:.1f} Z" fill="{pc}"/></g>')
    a(g)
    text(x, y + r + 20 * s, name + (" (absent)" if absent else ""), 16 * s, "bold", "#7b8794" if absent else "#1f2933", halo=True)
    if name == "coordinator":
        text(x, y + r + 38 * s, "covered by the change owner", 13 * s, fill="#52606d", style='font-style="italic"', halo=True)

# ---- edge labels in the gap
def tag(x, y, s, col):
    w = 9 * len(s) + 18
    a(f'<rect x="{x-w/2:.1f}" y="{y-14:.1f}" width="{w:.1f}" height="24" rx="12" fill="#ffffff" stroke="{col}" stroke-width="1.2"/>')
    text(x, y + 3, s, 13, "bold", col)
xp, _ = ring(CY1, 180); tag(xp, SEP - 26, "review", "#4f74b8")
xu, _ = ring(CY1, 245); tag(xu - 84, SEP - 26, "stand-in signs", "#7b8794")

# ---- side panel
PX, PY, PW, PH = 1470, 300, 300, 450
a(f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="18" fill="#edf3fd" stroke="#7d9fd6" stroke-width="1.6" filter="url(#drop)"/>')
lines = [("Shared medium", 19, "bold", "#1f2933"), ("repo = source of truth", 14, "normal", "#334e68"), ("", 8, "", ""),
         ("working drafts", 15, "normal", "#1f2933"), ("↓ review", 15, "bold", "#4f74b8"), ("accepted artifacts", 15, "normal", "#1f2933"),
         ("+ interactions", 15, "normal", "#1f2933"), ("+ review records", 15, "normal", "#1f2933"),
         ("organized by change", 14, "normal", "#52606d"), ("", 8, "", ""),
         ("IN GIT", 13, "bold", "#334e68"), ("develop = current truth", 14, "normal", "#1f2933"),
         ("change branch = accepted zone", 14, "normal", "#1f2933"), ("working branch per contributor", 14, "normal", "#1f2933"),
         ("main = releases only", 14, "normal", "#1f2933")]
y = PY + 42
for s_, size, wgt, col in lines:
    if s_:
        text(PX + PW / 2, y, s_, size, wgt or "normal", col)
    y += size + 13

# ---- run queue and agent providers (internal infrastructure, outside the AI layer's disc)
MX, MY, MW, MH = 1470, 790, 300, 58
yl = 815
xl = CX + SRX * math.sqrt(1 - ((yl - CY2) / SRY) ** 2)
a(f'<line x1="{xl+6:.1f}" y1="{yl}" x2="{MX-4}" y2="{yl}" stroke="#7b5ea7" stroke-width="2" stroke-dasharray="6 5" marker-start="url(#ahs)" marker-end="url(#ah)"/>')
text(MX - 10, yl - 10, "run records", 13, "bold", "#4b347a", anchor="end", halo=True)
a(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" rx="12" fill="#f3eefb" stroke="#7b5ea7" stroke-width="1.6" filter="url(#drop)"/>')
text(MX + MW / 2, MY + 25, "Dispatcher: run queue", 17, "bold", "#4b347a")
text(MX + MW / 2, MY + 45, "prioritized FIFO · claim + lease", 13, fill="#52606d")
for i, t1 in enumerate(("dev · qa", "arch · sec", "pm · re · …")):
    px, py = MX + 2 + i * 100, MY + MH + 50
    a(f'<line x1="{px+48}" y1="{py-2}" x2="{px+48}" y2="{MY+MH+5}" stroke="#a48cc9" stroke-width="1.6" marker-end="url(#ah)"/>')
    a(f'<rect x="{px}" y="{py}" width="96" height="48" rx="8" fill="#ffffff" stroke="#a48cc9" stroke-width="1.3"/>')
    text(px + 48, py + 19, "agent provider", 11, "bold", "#4b347a")
    text(px + 48, py + 36, t1, 12, fill="#52606d")
text(MX + MW / 2, MY + MH + 50 + 48 + 22, "↑ agent providers claim runs (provider map)", 13, "bold", "#4b347a")

# ---- legend
LY = CY2 + DRY + T + 55
a(f'<rect x="40" y="{LY}" width="{W-80}" height="{H-LY-30}" rx="14" fill="#ffffff" stroke="#cbd2d9" stroke-width="1.2"/>')
leg = [("Upper disc", "human layer: people talk through the channels of the Exchange Space, e.g. tickets (GitHub Issues, Jira), chat (Slack, Teams), wiki (Confluence)."),
       ("Lower disc", "AI layer: counterparts interact through the Routing Space, which stays internal to the AI layer."),
       ("Amber pillar", "the exchange gateway: the AI layer's one contact with the channels. It reads and writes them on behalf of the AI counterparts."),
       ("Blue dashed", "review, both ways: a human signs AI drafts; the AI counterpart reviews human drafts. Independent review, a human signs."),
       ("Coordinator", "a discipline of its own: refines and prioritizes work within each change; it proposes, the change owner covers its human role and decides."),
       ("Dashed pill", "started on demand: a new change starts with only the dispatcher and the coordinator; other disciplines' runs start when needed."),
       ("Run queue", "part of the dispatcher, drawn outside the disc; agent providers claim the runs the provider map allows and start a fresh instance for each."),
       ("Blue cylinder", "both spaces read and write one shared medium, the source of truth. Channels carry conversation; truth lives in the medium."),
       ("Grey role", "the human role is absent; a stand-in from the coverage map signs after an isolated AI cross-review."),
       ("• • • •", "further disciplines join through the catalog (operations, data, compliance, …).")]
y = LY + 34
for k, v in leg:
    text(70, y, escape(k), 15, "bold", anchor="start")
    text(215, y, escape(v), 15, fill="#334e68", anchor="start")
    y += 27
a("</svg>")
open(OUT, "w").write("\n".join(out))
print("written", OUT)
