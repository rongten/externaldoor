# SPDX-FileCopyrightText: 2026 Raimondo Giammanco
# SPDX-License-Identifier: CERN-OHL-W-2.0

"""IKEA-style line illustrations for the DIY build guide (isometric, few words)."""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch

C30, S30 = math.cos(math.radians(30)), math.sin(math.radians(30))
LW = 1.3

def P(x, y, z):
    return ((x - y) * C30, (x + y) * S30 + z)

class Scene:
    def __init__(self):
        self.items = []          # (sortkey, drawfn)
    def box(self, x, y, z, dx, dy, dz, top="white", front="#ececec", left="#d6d6d6", lw=LW, ec="black", z_bias=0):
        def draw(ax):
            faces = [
                ([(x, y, z + dz), (x + dx, y, z + dz), (x + dx, y + dy, z + dz), (x, y + dy, z + dz)], top),
                ([(x, y, z), (x + dx, y, z), (x + dx, y, z + dz), (x, y, z + dz)], front),
                ([(x, y, z), (x, y + dy, z), (x, y + dy, z + dz), (x, y, z + dz)], left),
            ]
            for pts, fc in faces:
                ax.add_patch(Polygon([P(*p) for p in pts], closed=True, fc=fc, ec=ec, lw=lw, joinstyle="round"))
        cx, cy, cz = x + dx / 2, y + dy / 2, z + dz / 2
        self.items.append(((-(cx + cy) + z_bias, cz), draw))
    def raw(self, key, fn):
        self.items.append((key, fn))
    def render(self, ax):
        for _, fn in sorted(self.items, key=lambda t: t[0]):
            fn(ax)

def arrow(ax, a, b, color="black", lw=2.2, ms=18):
    ax.add_patch(FancyArrowPatch(P(*a), P(*b), arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw, zorder=50))

def badge(ax, x, y, n, r=38):
    ax.add_patch(Circle((x, y), r, fc="white", ec="black", lw=1.6, zorder=60))
    ax.text(x, y, str(n), ha="center", va="center", fontsize=13, weight="bold", zorder=61)

def label(ax, xyz, t, fs=11, **k):
    x, y = P(*xyz)
    ax.text(x, y, t, fontsize=fs, ha="center", va="center", zorder=70, **k)

def callout(ax, xyz, txt_xy, t, fs=11, **k):
    ax.annotate(t, xy=P(*xyz), xytext=txt_xy, fontsize=fs, va="center", zorder=80,
                arrowprops=dict(arrowstyle="-", lw=1, color="black"), **k)

def finish(fig, ax, name, title, pad=80):
    ax.set_aspect("equal"); ax.axis("off"); ax.autoscale_view()
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
    ax.set_xlim(x0 - pad, x1 + pad); ax.set_ylim(y0 - pad, y1 + pad)
    fig.text(0.02, 0.97, title, fontsize=15, weight="bold", va="top")
    fig.savefig(f"out_fr/ikea_{name}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

def new():
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.plot([], [])
    return fig, ax

# common geometry (mm) - panel lying on the floor: x = width, y = height, z = thickness
W, L, T = 967, 2080, 160
eb, jb = 18, 44
RAIL = 1218

# ------------------------------------------------------------------ 0. parts (grid)
items = [  # dx, dy, dz, label, colour
    (18, 900, 160, "2x  montant 18 × 160 × 2080", "white"),
    (44, 900, 160, "2x  montant 44 × 160 × 2080", "white"),
    (22, 900, 160, "2x  planche 22 × 160 × 2080", "white"),
    (22, 900, 54, "4x  liteau 22 × 54 × 2080", "white"),
    (600, 18, 160, "9x  traverse 18 × 160", "white"),
    (600, 1200, 160, "11x  PIR 1200 × 600 × 160", "#fbf3d6"),
    (1000, 1226, 3, "6x  parement 3 mm", "#f4f6f8"),
    (20, 900, 40, "2x  tube alu 20 × 40 × 2000", "#e9eef2"),
    (100, 70, 40, "12x  cale bois dur", "#e9d6b5"),
    (1030, 20, 175, "6x  planche PEHD 20 × 175", "#dfe9f3"),
    (30, 30, 400, "2x  rail U alu 400 mm", "#e9eef2"),
]
small = ["8 m  joint bulbe 40 mm", "3 m  joint bulbe 20 mm", "bandes mousse EPDM", "6x  grenouillère",
         "6x  poignée", "2x  goupille + 2x coin", "3x  profil Z", "vis · colle · ruban"]
fig = plt.figure(figsize=(12, 7.5))
fig.text(0.02, 0.97, "Pièces", fontsize=15, weight="bold", va="top")
fig.set_size_inches(12, 10.5)
for k, (dx, dy, dz, t, col) in enumerate(items):
    ax = fig.add_axes([0.02 + (k % 4) * 0.245, 0.64 - (k // 4) * 0.31, 0.22, 0.27])
    sc = Scene(); sc.box(0, 0, 0, dx, dy, dz, top=col); sc.render(ax)
    ax.set_aspect("equal"); ax.axis("off"); ax.autoscale_view()
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim(); m = max(x1 - x0, y1 - y0) * 0.12
    ax.set_xlim(x0 - m, x1 + m); ax.set_ylim(y0 - m * 2.2, y1 + m)
    ax.text((x0 + x1) / 2, y0 - m * 1.4, t, ha="center", fontsize=10.5, weight="bold")
ax = fig.add_axes([0.76, 0.02, 0.24, 0.29]); ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
for k, t in enumerate(small):
    ax.add_patch(Circle((0.06, 0.93 - k * 0.12), 0.035, fc="white", ec="black", lw=1.2))
    ax.text(0.14, 0.93 - k * 0.12, t, fontsize=10.5, va="center", weight="bold")
fig.savefig("out_fr/ikea_0_parts.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig)

# ------------------------------------------------------------------ B. built-up grooves and tongues
fig, ax = new(); s = Scene()
Ls = 1100
s.box(22, 0, 0, 22, Ls, 160, top="#f3e3c6")                       # backing board
s.box(-330, 0, 0, 22, Ls, 54, top="#f3e3c6", z_bias=-9000)        # strip, exploded
s.box(-330, 0, 106, 22, Ls, 54, top="#f3e3c6", z_bias=-9000)
s.box(700, 0, 0, jb, Ls, 160, top="#f3e3c6")
s.box(680, 40, 60, 20, Ls - 80, 40, top="#e9eef2", z_bias=99999)  # tube screwed on the surface
s.render(ax)
arrow(ax, (-250, 500, 30), (-10, 500, 30)); arrow(ax, (-250, 500, 135), (-10, 500, 135))
label(ax, (-700, 300, 80), "coller +\nvisser", fs=12, weight="bold")
label(ax, (-200, 1300, 80), "54 · 52 · 54", fs=13, weight="bold")
label(ax, (500, 1250, 220), "tube en applique", fs=12, weight="bold")
x, y = P(44, 0, 0); ax.text(x + 30, y - 60, "2x  panneaux latéraux", fontsize=13, weight="bold", va="top")
x, y = P(744, 0, 0); ax.text(x + 30, y - 60, "2x  panneau central", fontsize=13, weight="bold", va="top")
x, y = P(22, 0, 160); badge(ax, x - 60, y + 40, 1)
x, y = P(700, 0, 160); badge(ax, x - 60, y + 40, 2)
finish(fig, ax, "B_timber", "B · Rainures rapportées et languettes")

# ------------------------------------------------------------------ C. frame
fig, ax = new(); s = Scene()
def frame(s, ox=0, oy=0, mid=True, rails=True):
    s.box(ox, oy, 0, eb, L, T, top="#f3e3c6")
    s.box(ox + W - jb, oy, 0, jb, L, T, top="#f3e3c6")
    if rails:
        s.box(ox + eb, oy, 0, W - eb - jb, eb, T, top="#f3e3c6")
        s.box(ox + eb, oy + L - eb, 0, W - eb - jb, eb, T, top="#f3e3c6")
        if mid: s.box(ox + eb, oy + RAIL, 0, W - eb - jb, eb, T, top="#f3e3c6")
frame(s); s.render(ax)
for (x, y) in [(9, 9), (W - 22, 9), (9, L - 9), (W - 22, L - 9), (9, RAIL + 9), (W - 22, RAIL + 9)]:
    ax.add_patch(Circle(P(x, y, T), 14, fc="black", zorder=40))
x0, y0 = P(0, 0, T); x1, y1 = P(W, L, T); ax.plot([x0, x1], [y0, y1], "--", color="#c0392b", lw=1.4, zorder=45)
x0, y0 = P(W, 0, T); x1, y1 = P(0, L, T); ax.plot([x0, x1], [y0, y1], "--", color="#c0392b", lw=1.4, zorder=45)
label(ax, (W / 2, L / 2 + 150, T), "=", fs=28, weight="bold", color="#c0392b")
label(ax, (-260, RAIL, T), "1218", fs=12, weight="bold")
arrow(ax, (-150, 0, T), (-150, RAIL, T), lw=1.2, ms=10)
ax.text(*P(W + 400, 200, 0), "colle +\n2 vis\npar angle", fontsize=11)
ax.text(*P(W + 500, L, 0), "3x", fontsize=18, weight="bold")
finish(fig, ax, "C_frame", "C · Cadre")

# ------------------------------------------------------------------ D. PIR
fig, ax = new(); s = Scene()
frame(s)
core = W - eb - jb
s.box(eb, eb, 0, core, 600, T, top="#fbf3d6")
s.box(eb, eb + 600, 0, core, 600, T, top="#fbf3d6")
s.box(eb, RAIL + eb, 700, core, 600, T, top="#fbf3d6", z_bias=99999)
s.render(ax)
arrow(ax, (eb + core / 2, RAIL + 300, 690), (eb + core / 2, RAIL + 300, 220))
for k in range(5):
    y = RAIL + eb + 100 + k * 110
    x0, y0 = P(W - jb, y, T); ax.plot([x0, x0 + 18], [y0, y0 + 10], color="#c0392b", lw=2.2, zorder=46)
ax.text(*P(W + 380, RAIL + 600, 0), "colle\nmousse PU", fontsize=11, color="#c0392b")
ax.add_patch(Circle(P(-500, 400, 0), 90, fc="white", ec="black", lw=LW)); ax.add_patch(Circle(P(-500, 400, 0), 35, fc="#ddd", ec="black", lw=1))
ax.text(*P(-430, 120, 0), "ruban alu\n2 faces", fontsize=10)
ax.text(*P(W + 300, -200, 0), "24 h", fontsize=18, weight="bold")
finish(fig, ax, "D_pir", "D · PIR")

# ------------------------------------------------------------------ E. blocks
fig, ax = new(); s = Scene()
frame(s)
s.box(eb, eb, 0, core, L - 2 * eb, T, top="#fbf3d6")
s.render(ax)
def pocket(x, y, w=100, h=70):
    ax.add_patch(Polygon([P(x, y, T), P(x + w, y, T), P(x + w, y + h, T), P(x, y + h, T)], fc="#333", ec="black", zorder=41))
for yy in (416, 1040, 1664): pocket(W - jb - 100, yy - 35)
for yy in (830, 1290): pocket(W / 2 - 50, yy - 35)
s2 = Scene(); s2.box(W - jb - 100, 1664 - 35, 450, 100, 70, 40, top="#e9d6b5"); s2.render(ax)
arrow(ax, (W - jb - 50, 1664, 430), (W - jb - 50, 1664, 190))
tx, ty = P(W + 500, 1500, 0); callout(ax, (W - jb - 50, 1040, T), (tx, ty), "3x cale grenouillère\n416 · 1040 · 1664 mm")
tx, ty = P(-300, 1700, 400); callout(ax, (W / 2, 1290, T), (tx, ty), "2x cale poignée\n830 · 1290 mm")
ax.text(*P(-600, 600, -100), "logements 40 mm,\ncales collées affleurantes", fontsize=11, weight="bold")
finish(fig, ax, "E_blocks", "E · Cales en bois dur")

# ------------------------------------------------------------------ F. facings
fig, ax = new(); s = Scene()
s.box(0, 0, 0, W, L, T, top="#fbf3d6")
lo, hi = 1226, 912
s.box(-60, 0, T, W + 60 - 52, lo, 3, top="#f4f6f8", z_bias=-1)
s.box(-60, lo + 2, T + 450, W + 60 - 52, hi, 3, top="#f4f6f8", z_bias=99999)
s.render(ax)
arrow(ax, (W / 2, lo + hi / 2, T + 440), (W / 2, lo + hi / 2, T + 60))
badge(ax, *P(W / 2, lo / 2, T + 3), 1); badge(ax, *P(W / 2, lo + hi / 2, T + 460), 2)
sz = Scene(); sz.box(-60, lo - 40, T + 250, W + 8, 20, 18, top="#cfd6dc"); sz.render(ax)
ax.text(*P(W + 300, lo + 100, T + 250), "3  profil Z", fontsize=12, weight="bold")
ax.text(*P(-500, 300, 0), "MS polymère\ntous les 150 mm", fontsize=10.5)
label(ax, (-130, L / 2, T), "60", fs=12, weight="bold")
ax.text(*P(W + 250, -150, 0), "24 h", fontsize=18, weight="bold")
finish(fig, ax, "F_facings", "F · Parements")

# ------------------------------------------------------------------ G. seals and hardware (panel standing, seen from front)
fig, ax = new(); s = Scene()
# standing panel: x = width, y = thickness (depth), z = height
H = L
s.box(0, 0, 10, W, T, H, top="#fbf3d6", front="#f4f6f8", left="#e2c79a")
s.box(-34, 30, 10, 34, 100, H, top="black", front="#222", left="#222", z_bias=1)       # outer bulb (left panel)
s.box(0, 30, 10 + H, W, 100, 30, top="#222", front="#222", left="#222", z_bias=-3)     # top bulb
s.render(ax)
for z in (416, 1040, 1664):
    x, y = P(W - 120, 0, z); ax.add_patch(Polygon([(x, y), (x + 70, y + 40), (x + 70, y + 70), (x, y + 30)], fc="#9aa3ab", ec="black", zorder=40))
for z in (830, 1290):
    x, y = P(W / 2 - 60, 0, z); ax.plot([x, x + 104], [y, y + 60], color="black", lw=5, solid_capstyle="round", zorder=40)
tx, ty = P(-1500, 0, H * 0.75); callout(ax, (-30, 0, H * 0.7), (tx, ty), "joint bulbe 40 mm\n(chant extérieur + haut)")
tx, ty = P(W + 500, 0, 1900); callout(ax, (W - 90, 0, 1664 + 30), (tx, ty), "grenouillère, 3x\ncôté joint")
tx, ty = P(W + 500, 0, 1150); callout(ax, (W / 2, 0, 1290 + 30), (tx, ty), "poignée, 2x")
tx, ty = P(-1500, 0, 100); callout(ax, (60, 100, 10), (tx, ty), "joint bulbe 20 mm dessous,\nà 85 mm de la face avant", fs=10)
finish(fig, ax, "G_hardware", "G · Joints et quincaillerie")

# ------------------------------------------------------------------ H. fitting (plan view, three steps)
fig, axs = plt.subplots(1, 3, figsize=(12, 4.2))
for k, ax in enumerate(axs):
    ax.set_aspect("equal"); ax.axis("off")
    for x0 in (-60, 1000):
        ax.add_patch(Polygon([(x0, 0), (x0 + 60, 0), (x0 + 60, 260), (x0, 260)], fc="white", ec="black", hatch="///", lw=1))
    sp = 25 if k == 0 else 0
    ax.add_patch(Polygon([(0 - sp, 40), (320 - sp, 40), (320 - sp, 200), (0 - sp, 200)], fc="#fbf3d6", ec="black", lw=LW))
    ax.add_patch(Polygon([(680 + sp, 40), (1000 + sp, 40), (1000 + sp, 200), (680 + sp, 200)], fc="#fbf3d6", ec="black", lw=LW))
    my = -260 if k == 0 else 40
    ax.add_patch(Polygon([(330, my), (670, my), (670, my + 160), (330, my + 160)], fc="#fde9c4", ec="black", lw=LW))
    if k == 0:
        for a, b in (((250, -30), (120, -30)), ((750, -30), (880, -30))):
            ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=16, lw=2, color="black"))
        ax.add_patch(FancyArrowPatch((500, -90), (500, 20), arrowstyle="-|>", mutation_scale=18, lw=2.2, color="black"))
    if k == 2:
        for x in (330, 670):
            ax.add_patch(Polygon([(x - 45, 15), (x + 45, 15), (x + 45, 38), (x - 45, 38)], fc="#555", ec="black"))
        ax.add_patch(Polygon([(-130, -32), (1130, -32), (1130, -8), (-130, -8)], fc="#dfe9f3", ec="black", lw=LW))
        for x in (-150, 1110): ax.add_patch(Polygon([(x, -40), (x + 40, -40), (x + 40, 0), (x, 0)], fc="#9aa3ab", ec="black"))
        ax.text(500, -110, "6x clic  ·  barrière rang 1", ha="center", fontsize=11, weight="bold")
    ax.add_patch(Circle((40, 330), 38, fc="white", ec="black", lw=1.6)); ax.text(40, 330, str(k + 1), ha="center", va="center", fontsize=13, weight="bold")
    ax.set_xlim(-180, 1180); ax.set_ylim(-320, 380)
fig.text(0.02, 0.97, "H · Pose", fontsize=15, weight="bold", va="top")
fig.savefig("out_fr/ikea_H_fitting.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig)
# ------------------------------------------------------------------ I. flood barrier (front view)
fig, ax = plt.subplots(figsize=(11, 6.2)); ax.set_aspect("equal"); ax.axis("off")
OW = 2965
ax.add_patch(Polygon([(-350, 0), (OW + 350, 0), (OW + 350, 900), (-350, 900)], fc="white", ec="none", hatch="///", lw=0))
ax.add_patch(Polygon([(-30, 10), (OW + 30, 10), (OW + 30, 900), (-30, 900)], fc="#f4f6f8", ec="black", lw=LW))
for xj in (OW / 3, 2 * OW / 3): ax.plot([xj, xj], [10, 900], color="black", lw=0.8)
ax.plot([-350, OW + 350], [0, 0], color="black", lw=2)
for x0 in (-110, OW + 40):
    ax.add_patch(Polygon([(x0, 0), (x0 + 70, 0), (x0 + 70, 400), (x0, 400)], fc="#9aa3ab", ec="black", lw=LW))
    ax.add_patch(Circle((x0 + 35, 375), 9, fc="black"))
row = 175; ln = (OW + 130) / 3
for r in range(2):
    for k in range(3):
        x0 = -65 + k * ln; y0 = r * row + (420 if (r == 1 and k == 1) else 0)
        ax.add_patch(Polygon([(x0 + 3, y0 + 3), (x0 + ln - 3, y0 + 3), (x0 + ln - 3, y0 + row - 3), (x0 + 3, y0 + row - 3)], fc="#dfe9f3", ec="black", lw=LW, zorder=5))
ax.add_patch(FancyArrowPatch((OW / 2, 560), (OW / 2, 380), arrowstyle="-|>", mutation_scale=20, lw=2.4, color="black", zorder=20))
ax.plot([-65, OW + 65], [3, 3], color="#222", lw=4, zorder=6)
ax.annotate("2x rail U sur la façade\n+ goupille et coin", xy=(-75, 330), xytext=(-1300, -200), fontsize=11, arrowprops=dict(arrowstyle="-", lw=1))
ax.annotate("EPDM sous le rang 1", xy=(300, 3), xytext=(700, -230), fontsize=11, arrowprops=dict(arrowstyle="-", lw=1))
ax.annotate("parements de l'habillage derrière", xy=(OW - 300, 800), xytext=(OW + 420, 750), fontsize=11, arrowprops=dict(arrowstyle="-", lw=1))
ax.text(OW + 420, 170, "2 rangs\n= 350 mm", fontsize=13, weight="bold", va="center")
for k, (x, y) in enumerate([(OW / 6, 87), (OW / 2, 650)]):
    ax.add_patch(Circle((x, y + (0 if k else 0)), 55, fc="white", ec="black", lw=1.6, zorder=30)); ax.text(x, y, str(k + 1), ha="center", va="center", fontsize=13, weight="bold", zorder=31)
ax.set_xlim(-1350, OW + 1300); ax.set_ylim(-330, 1000)
fig.text(0.02, 0.97, "I · Barrière anti-inondation", fontsize=15, weight="bold", va="top")
fig.savefig("out_fr/ikea_I_barrier.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("ok")
