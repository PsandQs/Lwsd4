#!/usr/bin/env python3
"""Generate a multi-sheet architectural blueprint set (ARCH D, blueprint style)."""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Arc, Circle, Rectangle, Polygon

# ---------------------------------------------------------------- palette ----
BG = "#0d2d59"   # blueprint ground
LN = "#eaf2fc"   # primary linework
DM = "#a9c4e6"   # dimensions / light linework
FD = "#7d9ecb"   # faint linework
SHEET_W, SHEET_H = 36.0, 24.0

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "text.color": LN,
})

PROJECT = "RUE RESIDENCE"
SUB = "A SINGLE-FAMILY DWELLING  |  LOT 4, BLOCK 2, FAIRVIEW ADDITION"
SHEETS = [
    ("G-001", "COVER SHEET, INDEX & GENERAL NOTES", "AS NOTED"),
    ("G-002", "CODE COMPLIANCE & ENERGY TABLES", "N.T.S."),
    ("C-101", "SITE PLAN", '1" = 10\'-0"'),
    ("S-101", "FOUNDATION PLAN", '1/4" = 1\'-0"'),
    ("S-201", "ROOF FRAMING & BRACED WALL PLAN", '1/4" = 1\'-0"'),
    ("S-501", "STRUCTURAL DETAILS", "AS NOTED"),
    ("A-101", "FLOOR PLAN", '1/4" = 1\'-0"'),
    ("A-102", "ROOF PLAN", '1/8" = 1\'-0"'),
    ("A-201", "EXTERIOR ELEVATIONS - FRONT & REAR", '1/4" = 1\'-0"'),
    ("A-202", "EXTERIOR ELEVATIONS - LEFT & RIGHT", '1/4" = 1\'-0"'),
    ("A-301", "BUILDING SECTION & WALL SECTION", "AS NOTED"),
    ("A-601", "DOOR & WINDOW SCHEDULES", "N.T.S."),
    ("E-101", "ELECTRICAL PLAN", '1/4" = 1\'-0"'),
    ("MP-101", "PLUMBING & MECHANICAL PLAN", '1/4" = 1\'-0"'),
]

def sheet_idx(code):
    return [s[0] for s in SHEETS].index(code)

# ------------------------------------------------------------- sheet setup ---
def paper_axes(fig):
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, SHEET_W)
    ax.set_ylim(0, SHEET_H)
    ax.axis("off")
    fig.patch.set_facecolor(BG)
    return ax

def rect(ax, x, y, w, h, lw=1.0, color=LN, fill=False, fc=None, ls="-", z=3):
    ax.add_patch(Rectangle((x, y), w, h, fill=fill, facecolor=fc or color,
                           edgecolor=color, lw=lw, ls=ls, zorder=z))

def txt(ax, x, y, s, size=7, color=LN, ha="left", va="baseline", rot=0,
        weight="normal", z=6, family=None, ls=1.15):
    ax.text(x, y, s, size=size, color=color, ha=ha, va=va, rotation=rot,
            weight=weight, zorder=z, family=family, linespacing=ls)

def sheet_frame(fig, code):
    """Border, grid reference ticks, title block. Returns paper axes."""
    axp = paper_axes(fig)
    idx = sheet_idx(code) if isinstance(code, str) else code
    no, title, scale = SHEETS[idx]
    # double border
    rect(axp, 0.35, 0.35, SHEET_W - 0.70, SHEET_H - 0.70, lw=2.2)
    rect(axp, 0.55, 0.55, SHEET_W - 1.10, SHEET_H - 1.10, lw=0.8)
    # grid reference ticks
    cols = 8
    for i in range(1, cols):
        x = 0.55 + (SHEET_W - 1.10) * i / cols
        for y0, y1 in ((0.35, 0.55), (SHEET_H - 0.55, SHEET_H - 0.35)):
            axp.plot([x, x], [y0, y1], color=LN, lw=0.8)
    for i in range(cols):
        x = 0.55 + (SHEET_W - 1.10) * (i + 0.5) / cols
        txt(axp, x, 0.40, str(cols - i), size=6, ha="center", color=DM)
        txt(axp, x, SHEET_H - 0.51, str(cols - i), size=6, ha="center", color=DM)
    rows = 6
    for i in range(1, rows):
        y = 0.55 + (SHEET_H - 1.10) * i / rows
        for x0, x1 in ((0.35, 0.55), (SHEET_W - 0.55, SHEET_W - 0.35)):
            axp.plot([x0, x1], [y, y], color=LN, lw=0.8)
    for i in range(rows):
        y = 0.55 + (SHEET_H - 1.10) * (i + 0.5) / rows
        txt(axp, 0.45, y, chr(ord("A") + rows - 1 - i), size=6, ha="center",
            va="center", color=DM)
        txt(axp, SHEET_W - 0.45, y, chr(ord("A") + rows - 1 - i), size=6,
            ha="center", va="center", color=DM)
    # ---------------- title block (right strip) ----------------
    tb_x, tb_w = SHEET_W - 3.85, 3.30
    rect(axp, tb_x, 0.55, tb_w, SHEET_H - 1.10, lw=1.6)
    yy = SHEET_H - 0.55
    def hline(y):
        axp.plot([tb_x, tb_x + tb_w], [y, y], color=LN, lw=1.0)
    # firm block
    hline(yy - 2.1)
    txt(axp, tb_x + tb_w / 2, yy - 0.75, "MERIDIAN & VAULT", size=13,
        ha="center", weight="bold")
    txt(axp, tb_x + tb_w / 2, yy - 1.12, "RESIDENTIAL DESIGN STUDIO", size=6.5,
        ha="center", color=DM)
    txt(axp, tb_x + tb_w / 2, yy - 1.48,
        "412 DRAFTING ROW, SUITE 2B\nANYTOWN, USA 00000  |  (555) 014-0042",
        size=5.5, ha="center", va="top", color=DM)
    # project block
    hline(yy - 3.9)
    txt(axp, tb_x + tb_w / 2, yy - 2.65, PROJECT, size=12.5, ha="center",
        weight="bold")
    txt(axp, tb_x + tb_w / 2, yy - 3.05,
        "NEW SINGLE-FAMILY RESIDENCE", size=6.5, ha="center")
    txt(axp, tb_x + tb_w / 2, yy - 3.45,
        "LOT 4, BLOCK 2, FAIRVIEW ADDITION\nANYTOWN, USA", size=6, ha="center",
        va="top", color=DM)
    # issue / revision table
    hline(yy - 6.0)
    txt(axp, tb_x + 0.15, yy - 4.22, "ISSUE / REVISION", size=6, weight="bold")
    issues = [("A", "2026-08-08", "ISSUED FOR PRELIM. REVIEW"),
              ("-", "", ""), ("-", "", ""), ("-", "", "")]
    for i, (rv, dt, ds) in enumerate(issues):
        y = yy - 4.62 - i * 0.32
        txt(axp, tb_x + 0.18, y, rv, size=5.5, color=DM)
        txt(axp, tb_x + 0.55, y, dt, size=5.5, color=DM)
        txt(axp, tb_x + 1.45, y, ds, size=5.0, color=DM)
    # stamp box
    hline(yy - 9.4)
    rect(axp, tb_x + 0.35, yy - 9.1, tb_w - 0.70, 2.55, lw=0.8, ls=(0, (4, 3)))
    txt(axp, tb_x + tb_w / 2, yy - 7.35, "NOT FOR\nCONSTRUCTION", size=11,
        ha="center", va="center", weight="bold", rot=18, color=DM)
    txt(axp, tb_x + tb_w / 2, yy - 8.85,
        "SAMPLE DRAWING SET - REQUIRES REVIEW,\nADAPTATION & SEAL BY A LICENSED\n"
        "PROFESSIONAL PRIOR TO PERMIT OR USE",
        size=4.8, ha="center", va="center", color=DM)
    # management block
    hline(yy - 12.1)
    fields = [("PROJECT NO.", "2608-04"), ("DRAWN BY", "C.F."),
              ("CHECKED BY", "M.V."), ("DATE", "08 AUG 2026"),
              ("SCALE", scale), ("SHEET SIZE", 'ARCH D (24" x 36")')]
    for i, (k, v) in enumerate(fields):
        y = yy - 9.75 - i * 0.38
        txt(axp, tb_x + 0.15, y, k, size=5.5, color=DM)
        txt(axp, tb_x + 1.55, y, v, size=6)
    # sheet title + number
    hline(2.75)
    twrap = title if len(title) <= 34 else title.replace(" - ", "\n")
    txt(axp, tb_x + tb_w / 2, (2.75 + yy - 12.1) / 2, twrap, size=8.5,
        ha="center", va="center", weight="bold")
    txt(axp, tb_x + 0.15, 2.35, "SHEET", size=6, color=DM)
    txt(axp, tb_x + tb_w / 2, 1.25, no, size=26, ha="center", va="center",
        weight="bold")
    txt(axp, tb_x + tb_w / 2, 0.72, f"SHEET {idx + 1} OF {len(SHEETS)}",
        size=6, ha="center", color=DM)
    return axp

def scaled_axes(fig, x_in, y_in, w_in, h_in, ipf, cx, cy):
    """Axes occupying a paper rectangle (inches) with data units in feet at a
    true scale of `ipf` inches per foot, centered on (cx, cy)."""
    ax = fig.add_axes([x_in / SHEET_W, y_in / SHEET_H,
                       w_in / SHEET_W, h_in / SHEET_H])
    hw, hh = w_in / ipf / 2, h_in / ipf / 2
    ax.set_xlim(cx - hw, cx + hw)
    ax.set_ylim(cy - hh, cy + hh)
    ax.axis("off")
    ax.patch.set_alpha(0)
    return ax

# ------------------------------------------------------------- annotation ---
def fmt_ft(v):
    sign = "-" if v < 0 else ""
    v = abs(v)
    f = int(v + 1e-9)
    i = round((v - f) * 12)
    if i == 12:
        f, i = f + 1, 0
    return f"{sign}{f}'-{i}\""

def tick(ax, x, y, s=0.45):
    ax.plot([x - s / 2, x + s / 2], [y - s / 2, y + s / 2], color=LN, lw=1.1,
            zorder=6)

def dimh(ax, x1, x2, y_wall, y_dim, label=None, size=6.5):
    for x in (x1, x2):
        ax.plot([x, x], [y_wall, y_dim + math.copysign(0.35, y_dim - y_wall)],
                color=DM, lw=0.6, zorder=5)
    ax.plot([x1, x2], [y_dim, y_dim], color=DM, lw=0.8, zorder=5)
    tick(ax, x1, y_dim)
    tick(ax, x2, y_dim)
    txt(ax, (x1 + x2) / 2, y_dim + 0.35, label or fmt_ft(x2 - x1), size=size,
        ha="center", color=LN)

def dimv(ax, y1, y2, x_wall, x_dim, label=None, size=6.5):
    for y in (y1, y2):
        ax.plot([x_wall, x_dim + math.copysign(0.35, x_dim - x_wall)], [y, y],
                color=DM, lw=0.6, zorder=5)
    ax.plot([x_dim, x_dim], [y1, y2], color=DM, lw=0.8, zorder=5)
    tick(ax, x_dim, y1)
    tick(ax, x_dim, y2)
    txt(ax, x_dim - 0.35, (y1 + y2) / 2, label or fmt_ft(y2 - y1), size=size,
        ha="center", va="center", rot=90, color=LN)

def leader(ax, x0, y0, x1, y1, s, size=5.8, ha="left", dy=0.0):
    ax.annotate("", xy=(x0, y0), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color=DM, lw=0.8,
                                shrinkA=0, shrinkB=0), zorder=6)
    txt(ax, x1 + (0.25 if ha == "left" else -0.25), y1 + dy, s, size=size,
        ha=ha, va="center", color=LN)

def north_arrow(axp, x, y, r=0.55):
    axp.add_patch(Circle((x, y), r, fill=False, ec=LN, lw=1.2, zorder=6))
    axp.add_patch(Polygon([(x, y + r * 0.75), (x - r * 0.32, y - r * 0.45),
                           (x, y - r * 0.15)], closed=True, fc=LN, ec=LN,
                          lw=0.8, zorder=6))
    axp.add_patch(Polygon([(x, y + r * 0.75), (x + r * 0.32, y - r * 0.45),
                           (x, y - r * 0.15)], closed=True, fill=False, ec=LN,
                          lw=0.8, zorder=6))
    txt(axp, x, y + r + 0.12, "N", size=9, ha="center", weight="bold")

def scale_bar(axp, x, y, ipf, feet=(0, 4, 8, 16), label='SCALE: 1/4" = 1\'-0"'):
    for i in range(len(feet) - 1):
        w = (feet[i + 1] - feet[i]) * ipf
        x0 = x + feet[i] * ipf
        rect(axp, x0, y, w, 0.14, lw=0.7,
             fill=(i % 2 == 0), fc=LN if i % 2 == 0 else BG)
        txt(axp, x0, y + 0.22, f"{feet[i]}'", size=5.5, ha="center", color=DM)
    txt(axp, x + feet[-1] * ipf, y + 0.22, f"{feet[-1]}'", size=5.5,
        ha="center", color=DM)
    txt(axp, x, y - 0.28, label, size=6.5, weight="bold")

# ------------------------------------------------------------ plan drawing ---
EXT_T, INT_T = 0.50, 0.38   # wall thicknesses (ft)
W, D = 60.0, 32.0           # footprint

def wallrect(ax, x1, y1, x2, y2, z=4, fc=LN):
    ax.add_patch(Rectangle((min(x1, x2), min(y1, y2)), abs(x2 - x1),
                           abs(y2 - y1), fc=fc, ec=fc, lw=0.3, zorder=z))

def punch(ax, cx, cy, w, orient, t):
    pad = 0.06
    if orient == "h":
        ax.add_patch(Rectangle((cx - w / 2, cy - t / 2 - pad), w, t + 2 * pad,
                               fc=BG, ec=BG, zorder=5))
    else:
        ax.add_patch(Rectangle((cx - t / 2 - pad, cy - w / 2), t + 2 * pad, w,
                               fc=BG, ec=BG, zorder=5))

def window(ax, cx, cy, w, orient, t=EXT_T):
    punch(ax, cx, cy, w, orient, t)
    if orient == "h":
        rect(ax, cx - w / 2, cy - t / 2, w, t, lw=0.9, z=6)
        ax.plot([cx - w / 2, cx + w / 2], [cy, cy], color=LN, lw=0.9, zorder=6)
    else:
        rect(ax, cx - t / 2, cy - w / 2, t, w, lw=0.9, z=6)
        ax.plot([cx, cx], [cy - w / 2, cy + w / 2], color=LN, lw=0.9, zorder=6)

def door(ax, cx, cy, w, orient, t=INT_T, hinge=-1, swing=1):
    """hinge=-1 jamb at lesser coord; swing=+1 opens toward +normal."""
    punch(ax, cx, cy, w, orient, t)
    if orient == "h":
        hx, hy = cx + hinge * w / 2, cy
        ux, uy = -hinge, 0.0
        vx, vy = 0.0, float(swing)
    else:
        hx, hy = cx, cy + hinge * w / 2
        ux, uy = 0.0, -hinge
        vx, vy = float(swing), 0.0
    ax.plot([hx, hx + vx * w], [hy, hy + vy * w], color=LN, lw=1.1, zorder=6)
    a_u = math.degrees(math.atan2(uy, ux))
    a_v = math.degrees(math.atan2(vy, vx))
    t1, t2 = sorted((a_u % 360, a_v % 360))
    if t2 - t1 > 180:
        t1, t2 = t2, t1 + 360
    ax.add_patch(Arc((hx, hy), 2 * w, 2 * w, theta1=t1, theta2=t2, ec=DM,
                     lw=0.7, ls=(0, (3, 2)), zorder=6))

def opening(ax, cx, cy, w, orient, t=INT_T):
    punch(ax, cx, cy, w, orient, t)
    if orient == "h":
        for dy in (-t / 2, t / 2):
            ax.plot([cx - w / 2, cx + w / 2], [cy + dy, cy + dy], color=DM,
                    lw=0.7, ls=(0, (2, 2)), zorder=6)
    else:
        for dx in (-t / 2, t / 2):
            ax.plot([cx + dx, cx + dx], [cy - w / 2, cy + w / 2], color=DM,
                    lw=0.7, ls=(0, (2, 2)), zorder=6)

def tag(ax, x, y, label, shape="c", r=0.85, size=5.5):
    if shape == "c":
        ax.add_patch(Circle((x, y), r, fill=True, fc=BG, ec=LN, lw=0.9,
                            zorder=7))
    else:
        pts = [(x + r * math.cos(math.radians(a)),
                y + r * math.sin(math.radians(a)))
               for a in (0, 60, 120, 180, 240, 300)]
        ax.add_patch(Polygon(pts, closed=True, fc=BG, ec=LN, lw=0.9, zorder=7))
    txt(ax, x, y, label, size=size, ha="center", va="center", z=8)

ROOMS = [
    (0, 0, 22, 22, "GARAGE", "2-CAR  |  SLOPE SLAB 1/8\"/FT TO DOOR"),
    (0, 22, 8, 32, "LAUNDRY /\nMUD", None),
    (8, 22, 22, 32, "KITCHEN", None),
    (22, 22, 34, 32, "DINING", None),
    (34, 27, 38, 32, "PANTRY", None),
    (34, 22, 38, 27, "PWDR.", None),
    (22, 8, 38, 22, "GREAT ROOM", "9'-0\" CLG."),
    (22, 0, 28, 8, "FOYER", None),
    (28, 0, 38, 8, "OFFICE", None),
    (38, 0, 49, 13, "BEDROOM 2", None),
    (49, 0, 60, 13, "BEDROOM 3", None),
    (38, 13, 54, 18, "HALL", None),
    (54, 13, 60, 21, "BATH 2", None),
    (38, 18, 46, 24, "W.I.C.", None),
    (38, 24, 46, 32, "PRIMARY\nBATH", None),
    (46, 18, 50, 21, "LIN.", None),
    (46, 21, 60, 32, "PRIMARY\nBEDROOM", None),
]

def draw_plan_body(ax, faint=False, rooms=True):
    """Walls + openings shared by floor & electrical plans."""
    col = FD if faint else LN
    def wr(x1, y1, x2, y2):
        wallrect(ax, x1, y1, x2, y2, fc=col)
    # exterior
    wr(0, 0, 60, EXT_T)
    wr(0, 32 - EXT_T, 60, 32)
    wr(0, 0, EXT_T, 32)
    wr(60 - EXT_T, 0, 60, 32)
    # interior
    h = INT_T / 2
    for x, y1, y2 in [(22, EXT_T, 32 - EXT_T), (8, 22, 32 - EXT_T),
                      (34, 22, 32 - EXT_T), (38, EXT_T, 32 - EXT_T),
                      (28, EXT_T, 8), (49, EXT_T, 13), (54, 13, 21),
                      (46, 18, 32 - EXT_T), (50, 18, 21)]:
        wr(x - h, y1, x + h, y2)
    for y, x1, x2 in [(22, EXT_T, 38), (27, 34, 38), (8, 22, 38),
                      (13, 38, 60 - EXT_T), (18, 38, 50),
                      (21, 46, 60 - EXT_T), (24, 38, 46)]:
        wr(x1, y - h, x2, y + h)
    if not rooms:
        return
    labels_sm = {"PANTRY", "PWDR.", "LIN.", "W.I.C.", "HALL"}
    for x1, y1, x2, y2, name, note in ROOMS:
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        sz = 6 if name in labels_sm else 8
        tcol = FD if faint else LN
        txt(ax, cx, cy + 0.2, name, size=sz, ha="center", va="center",
            weight="bold", color=tcol)
        if not faint:
            txt(ax, cx, cy - (1.6 if "\n" in name else 1.0),
                f"{fmt_ft(x2 - x1)} x {fmt_ft(y2 - y1)}", size=5.5,
                ha="center", va="center", color=DM)
            if note:
                txt(ax, cx, cy - (2.6 if "\n" in name else 2.0), note,
                    size=4.8, ha="center", va="center", color=DM)

def draw_openings(ax, with_tags=True):
    wtags, dtags = [], []
    def w_(cx, cy, w, o, mark):
        window(ax, cx, cy, w, o, EXT_T)
        wtags.append((cx, cy, w, o, mark))
    def d_(cx, cy, w, o, mark, t=INT_T, hinge=-1, swing=1):
        door(ax, cx, cy, w, o, t, hinge, swing)
        dtags.append((cx, cy, o, mark))
    # ---- exterior windows
    w_(33.0, 0.25, 3.0, "h", "A")          # office, front
    w_(44.0, 0.25, 4.0, "h", "B")          # bed 2 egress
    w_(54.5, 0.25, 4.0, "h", "B")          # bed 3 egress
    w_(4.25, 31.75, 2.5, "h", "C")         # laundry, rear
    w_(15.0, 31.75, 3.0, "h", "A")         # kitchen sink
    w_(41.0, 31.75, 2.0, "h", "D")         # primary bath (obscure)
    w_(53.0, 31.75, 4.0, "h", "B")         # primary bedroom rear
    w_(0.25, 27.25, 2.5, "v", "C")         # laundry, left
    w_(59.75, 6.0, 4.0, "v", "B")          # bed 3, right (egress)
    w_(59.75, 17.5, 2.0, "v", "D")         # bath 2 (obscure)
    w_(59.75, 26.5, 4.0, "v", "B")         # primary, right
    # ---- exterior doors
    d_(25.0, 0.25, 3.0, "h", "1", t=EXT_T, hinge=-1, swing=1)      # entry
    d_(28.0, 31.75, 6.0, "h", "2", t=EXT_T, hinge=-1, swing=-1)    # dining sldr
    punch(ax, 28.0, 31.75, 6.0, "h", EXT_T)                        # slider look
    ax.plot([25.0, 28.4], [31.62, 31.62], color=LN, lw=1.2, zorder=6)
    ax.plot([27.6, 31.0], [31.88, 31.88], color=LN, lw=1.2, zorder=6)
    d_(0.25, 18.3, 2.67, "v", "3", t=EXT_T, hinge=-1, swing=1)     # garage svc
    # garage overhead door
    punch(ax, 11.0, 0.25, 16.0, "h", EXT_T)
    ax.plot([3.0, 19.0], [0.28, 0.28], color=LN, lw=1.6, zorder=6)
    ax.plot([3.0, 19.0], [0.55, 0.55], color=DM, lw=0.7, ls=(0, (3, 2)),
            zorder=6)
    txt(ax, 11.0, 1.05, "16' x 7' OVERHEAD SECTIONAL DOOR", size=5, ha="center",
        color=DM)
    if with_tags:
        tag(ax, 11.0, -1.9, "4", "c")
        ax.plot([11.0, 11.0], [-1.05, 0.1], color=DM, lw=0.5, zorder=5)
    # ---- interior doors
    d_(4.8, 22.0, 2.67, "h", "5", hinge=-1, swing=1)      # garage -> laundry
    d_(8.0, 25.3, 2.67, "v", "6", hinge=-1, swing=1)      # laundry -> kitchen
    d_(28.0, 3.8, 2.67, "v", "6", hinge=-1, swing=1)      # office
    d_(36.2, 22.0, 2.33, "h", "7", hinge=1, swing=-1)     # powder
    d_(34.0, 29.2, 2.33, "v", "7", hinge=-1, swing=-1)    # pantry
    d_(41.3, 13.0, 2.67, "h", "6", hinge=-1, swing=-1)    # bed 2
    d_(56.3, 13.0, 2.67, "h", "6", hinge=1, swing=-1)     # bed 3
    d_(54.0, 15.3, 2.67, "v", "6", hinge=-1, swing=1)     # bath 2
    d_(50.0, 19.7, 2.0, "v", "8", hinge=-1, swing=-1)     # linen
    d_(51.8, 21.0, 2.67, "h", "6", hinge=-1, swing=1)     # primary bedroom
    d_(46.0, 22.6, 2.33, "v", "8", hinge=1, swing=-1)     # w.i.c.
    d_(46.0, 27.3, 2.67, "v", "6", hinge=-1, swing=1)     # primary bath
    # ---- cased openings
    opening(ax, 25.0, 8.0, 4.0, "h")       # foyer -> great room
    opening(ax, 29.0, 22.0, 6.0, "h")      # great room -> dining
    opening(ax, 22.0, 27.0, 6.0, "v")      # kitchen <-> dining
    opening(ax, 38.0, 15.5, 4.0, "v")      # great room -> hall
    if with_tags:
        for cx, cy, w, o, mark in wtags:
            if o == "h":
                ty = cy + (1.9 if cy > 16 else -1.9)
                ax.plot([cx, cx], [cy + math.copysign(0.35, ty - cy), ty -
                        math.copysign(0.8, ty - cy)], color=DM, lw=0.5, zorder=5)
                tag(ax, cx, ty, mark, "h")
            else:
                tx = cx + (1.9 if cx > 30 else -1.9)
                ax.plot([cx + math.copysign(0.35, tx - cx), tx -
                        math.copysign(0.8, tx - cx)], [cy, cy], color=DM,
                        lw=0.5, zorder=5)
                tag(ax, tx, cy, mark, "h")
        for cx, cy, o, mark in dtags:
            dx, dy = (1.5, 1.5) if o == "h" else (1.6, -1.4)
            tag(ax, cx + dx, cy + dy, mark, "c", r=0.75)

def draw_fixtures(ax):
    c = DM
    # kitchen counters (24" deep) + island + appliances
    ax.plot([8.19, 8.19 + 2, 8.19 + 2], [31.5, 31.5, 29.5], lw=0)  # noop guide
    rect(ax, 8.19, 29.5, 13.6, 2.0, lw=0.8, color=c)               # rear run
    rect(ax, 8.19, 22.19, 2.0, 7.3, lw=0.8, color=c)               # left run
    rect(ax, 12.0, 24.6, 6.0, 3.0, lw=0.8, color=c)                # island
    txt(ax, 15.0, 26.1, "ISLAND", size=4.8, ha="center", va="center", color=c)
    rect(ax, 13.7, 29.7, 2.6, 1.6, lw=0.7, color=c)                # sink
    ax.plot([14.2, 15.9], [30.5, 30.5], color=c, lw=0.5)
    rect(ax, 17.5, 29.55, 2.5, 1.95, lw=0.7, color=c)              # range
    for i in range(2):
        for j in range(2):
            ax.add_patch(Circle((18.15 + i * 1.2, 30.1 + j * 0.85), 0.28,
                                fill=False, ec=c, lw=0.5, zorder=6))
    rect(ax, 8.19, 22.19, 2.8, 2.8, lw=0.7, color=c)               # fridge
    txt(ax, 9.6, 23.6, "REF", size=4.5, ha="center", va="center", color=c)
    # laundry
    rect(ax, 0.6, 29.2, 2.3, 2.3, lw=0.7, color=c)
    rect(ax, 3.1, 29.2, 2.3, 2.3, lw=0.7, color=c)
    txt(ax, 1.75, 30.35, "W", size=5, ha="center", va="center", color=c)
    txt(ax, 4.25, 30.35, "D", size=5, ha="center", va="center", color=c)
    # powder: WC + lav
    ax.add_patch(Circle((35.2, 23.4), 0.65, fill=False, ec=c, lw=0.7, zorder=6))
    rect(ax, 34.6, 22.35, 1.2, 0.55, lw=0.7, color=c)
    rect(ax, 36.6, 22.3, 1.2, 1.4, lw=0.7, color=c)
    # bath 2: tub / WC / vanity
    rect(ax, 57.3, 13.3, 2.5, 5.0, lw=0.8, color=c)
    txt(ax, 58.55, 15.8, "TUB", size=4.5, ha="center", va="center", color=c,
        rot=90)
    ax.add_patch(Circle((55.6, 19.4), 0.65, fill=False, ec=c, lw=0.7, zorder=6))
    rect(ax, 54.35, 19.7, 1.15, 0.55, lw=0.7, color=c)
    rect(ax, 54.35, 13.3, 1.6, 3.6, lw=0.7, color=c)
    # primary bath: double vanity, shower, WC
    rect(ax, 38.3, 26.0, 1.8, 5.6, lw=0.8, color=c)
    ax.add_patch(Circle((39.2, 27.6), 0.5, fill=False, ec=c, lw=0.5, zorder=6))
    ax.add_patch(Circle((39.2, 30.1), 0.5, fill=False, ec=c, lw=0.5, zorder=6))
    rect(ax, 42.4, 28.2, 3.4, 3.5, lw=0.8, color=c)                # shower
    ax.plot([42.4, 45.8], [28.2, 31.7], color=c, lw=0.5)
    txt(ax, 44.1, 29.9, "SHWR", size=4.5, ha="center", va="center", color=c)
    ax.add_patch(Circle((44.6, 25.4), 0.65, fill=False, ec=c, lw=0.7, zorder=6))
    rect(ax, 44.0, 24.4, 1.2, 0.55, lw=0.7, color=c)
    # closet rods (dashed) + shelves
    for (x1, x2, y) in [(38.4, 45.8, 19.2), (38.4, 45.8, 23.0)]:
        ax.plot([x1, x2], [y, y], color=c, lw=0.6, ls=(0, (4, 2)), zorder=6)
    ax.plot([44.7, 44.7], [11.2, 12.8], lw=0)  # spacing guide
    for (x1, x2, y) in [(44.6, 48.7, 12.2), (49.6, 53.6, 12.2)]:
        ax.plot([x1, x2], [y, y], color=c, lw=0.6, ls=(0, (4, 2)), zorder=6)
        rect(ax, x1, y - 1.0, x2 - x1, 2.0, lw=0.5, color=c, ls=(0, (1, 2)))
        txt(ax, (x1 + x2) / 2, y - 0.55, "CLOS.", size=4.2, ha="center",
            color=c)
    # water heater + furnace in garage corner
    ax.add_patch(Circle((20.2, 20.3), 1.05, fill=False, ec=c, lw=0.7, zorder=6))
    txt(ax, 20.2, 20.3, "WH", size=4.5, ha="center", va="center", color=c)
    rect(ax, 16.9, 19.3, 2.0, 2.0, lw=0.7, color=c)
    txt(ax, 17.9, 20.3, "FAU", size=4.5, ha="center", va="center", color=c)

def section_marker(ax, x, y, letter, sheet, up=True):
    tag(ax, x, y, "", "c", r=1.0)
    txt(ax, x, y + 0.28, letter, size=5.5, ha="center", va="center", z=8,
        weight="bold")
    ax.plot([x - 1.0, x + 1.0], [y, y], color=LN, lw=0.8, zorder=8)
    txt(ax, x, y - 0.55, sheet, size=4.2, ha="center", va="center", z=8)
    dy = 1.0 if up else -1.0
    ax.add_patch(Polygon([(x - 0.55, y + dy), (x + 0.55, y + dy),
                          (x, y + dy * 1.9)], closed=True, fc=LN, ec=LN,
                         zorder=7))

# ================================================================= sheets ====
def sheet_cover(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "G-001")
    txt(axp, 16.2, 21.6, "THE", size=15, ha="center", color=DM)
    txt(axp, 16.2, 19.9, PROJECT, size=52, ha="center", weight="bold")
    txt(axp, 16.2, 18.9, SUB, size=10, ha="center", color=DM)
    axp.plot([4.0, 28.4], [18.35, 18.35], color=LN, lw=1.4)
    txt(axp, 16.2, 17.75,
        "A NEW ONE-STORY, 3-BEDROOM SINGLE-FAMILY RESIDENCE WITH ATTACHED "
        "2-CAR GARAGE   |   1,436 SF CONDITIONED  +  484 SF GARAGE",
        size=8, ha="center")

    # sheet index
    rect(axp, 1.2, 8.6, 9.0, 8.0, lw=1.2)
    txt(axp, 5.7, 15.9, "SHEET INDEX", size=10, ha="center", weight="bold")
    axp.plot([1.2, 10.2], [15.55, 15.55], color=LN, lw=0.8)
    for i, (no, title, _s) in enumerate(SHEETS):
        y = 15.05 - i * 0.44
        txt(axp, 1.6, y, no, size=6.4, weight="bold")
        txt(axp, 3.2, y, title, size=5.6, color=DM)

    # design criteria
    rect(axp, 1.2, 1.2, 9.0, 6.9, lw=1.2)
    txt(axp, 5.7, 7.55, "DESIGN CRITERIA", size=10, ha="center", weight="bold")
    axp.plot([1.2, 10.2], [7.2, 7.2], color=LN, lw=0.8)
    crit = [
        ("BUILDING CODE", "2021 INTERNATIONAL RESIDENTIAL CODE (IRC)"),
        ("ENERGY CODE", "2021 IECC - CLIMATE ZONE 4A (VERIFY LOCAL)"),
        ("ELECTRICAL", "NEC (NFPA 70), CURRENT ADOPTED EDITION"),
        ("MECH. / PLBG.", "IRC CH. 12-33 / VERIFY LOCAL AMENDMENTS"),
        ("OCCUPANCY / CONST.", "IRC R-3 / TYPE V-B, NON-SPRINKLERED*"),
        ("FLOOR LIVE LOAD", "40 PSF (SLEEPING 30 PSF) - IRC TABLE R301.5"),
        ("GROUND SNOW LOAD", "25 PSF (VERIFY LOCAL)"),
        ("ULT. WIND SPEED", "115 MPH, EXPOSURE B - IRC R301.2.1"),
        ("SEISMIC DESIGN CAT.", "B (VERIFY PER LOCAL DATA)"),
        ("FROST DEPTH", "24\" MIN. BELOW FINISH GRADE (VERIFY)"),
        ("SOIL BEARING", "1,500 PSF PRESUMED - IRC TABLE R401.4.1"),
    ]
    for i, (k, v) in enumerate(crit):
        y = 6.75 - i * 0.5
        txt(axp, 1.6, y, k, size=6, weight="bold")
        txt(axp, 5.0, y, v, size=5.8, color=DM)
    txt(axp, 1.6, 1.45, "* R313 SPRINKLERS WHERE LOCALLY ADOPTED",
        size=4.8, color=DM)

    # general notes, two columns
    notes = [
        "1. ALL WORK SHALL CONFORM TO THE 2021 IRC AND ALL CODES, ORDINANCES "
        "AND AMENDMENTS ADOPTED BY THE AUTHORITY HAVING JURISDICTION (AHJ).",
        "2. WRITTEN DIMENSIONS GOVERN OVER SCALED DIMENSIONS. DO NOT SCALE "
        "DRAWINGS. VERIFY ALL DIMENSIONS AND CONDITIONS ON SITE.",
        "3. CONTRACTOR SHALL VERIFY LOCATION OF ALL UTILITIES PRIOR TO "
        "EXCAVATION AND SHALL NOTIFY THE ONE-CALL SERVICE (811).",
        "4. EGRESS: EVERY SLEEPING ROOM SHALL HAVE AN EMERGENCY ESCAPE AND "
        "RESCUE OPENING PER IRC R310 - MIN. 5.7 SF NET CLEAR (5.0 SF AT "
        "GRADE FLOOR), MIN. 24\" CLEAR HT., 20\" CLEAR W., SILL MAX. 44\" AFF.",
        "5. SMOKE ALARMS PER IRC R314 IN EACH SLEEPING ROOM, OUTSIDE EACH "
        "SLEEPING AREA, AND ON EACH STORY; INTERCONNECTED W/ BATTERY BACKUP. "
        "CARBON MONOXIDE ALARMS PER IRC R315 OUTSIDE SLEEPING AREAS.",
        "6. GARAGE SEPARATION PER IRC R302.6: MIN. 1/2\" GYPSUM BOARD ON "
        "GARAGE SIDE OF WALLS COMMON TO DWELLING; 5/8\" TYPE X AT CEILINGS "
        "BELOW HABITABLE ROOMS. HOUSE-GARAGE DOOR PER R302.5.1: 1-3/8\" SOLID "
        "CORE OR 20-MIN. RATED, SELF-CLOSING & SELF-LATCHING.",
        "7. SAFETY GLAZING PER IRC R308.4 AT HAZARDOUS LOCATIONS INCLUDING "
        "DOORS, TUB/SHOWER ENCLOSURES, AND GLAZING WITHIN 24\" OF DOORS.",
        "8. ANCHOR BOLTS: 1/2\" DIA. x 10\" @ 6'-0\" O.C. MAX., 7\" MIN. "
        "EMBEDMENT, MIN. 2 PER PLATE SECTION, WITHIN 12\" OF PLATE ENDS, "
        "W/ 3\"x3\"x1/4\" PLATE WASHERS PER IRC R403.1.6.",
        "9. FOUNDATION: CONTINUOUS FOOTINGS TO BEAR MIN. 24\" BELOW FINISH "
        "GRADE ON UNDISTURBED SOIL OR ENGINEERED FILL. CONCRETE F'C = 3,000 "
        "PSI @ 28 DAYS MIN. (R402.2, TABLE R402.2).",
        "10. UNDER-SLAB: 4\" GRANULAR BASE W/ 6-MIL (CLASS A) VAPOR RETARDER, "
        "JOINTS LAPPED 6\" MIN., PER IRC R506.2.3.",
        "11. ENERGY (2021 IECC, CZ 4A): CEILING R-60; WOOD FRAME WALL R-20 "
        "CAVITY + R-5 CI (OR EQUIV. PER TABLE R402.1.3); SLAB EDGE R-10 TO "
        "2'-0\"; FENESTRATION U-0.30 MAX., SHGC 0.40; AIR SEALING & BLOWER "
        "DOOR TEST MAX. 3 ACH50 PER R402.4.",
        "12. FRAMING: ALL LUMBER SPF NO.2 OR BETTER U.N.O. ROOF TRUSSES "
        "DESIGNED, SEALED & SUBMITTED BY TRUSS MANUFACTURER PER IRC R802.10. "
        "PROVIDE HURRICANE CLIPS AT EACH TRUSS BEARING (R802.11).",
        "13. HEADERS U.N.O.: (2) 2x10 SPF #2 W/ 1/2\" PLYWOOD SPACER AT "
        "OPENINGS TO 6'-0\"; ENGINEERED LVL WHERE NOTED. VERIFY PER IRC "
        "TABLES R602.7(1)-(3).",
        "14. WALL BRACING PER IRC R602.10, METHOD CS-WSP: 7/16\" OSB "
        "SHEATHING, 8d NAILS @ 6\" EDGES / 12\" FIELD, CONTINUOUSLY SHEATHED.",
        "15. WATER-RESISTIVE BARRIER PER R703.2 OVER ALL EXTERIOR SHEATHING "
        "W/ FLASHING PER R703.4 AT ALL OPENINGS AND PENETRATIONS.",
        "16. ATTIC VENTILATION PER R806: NET FREE AREA 1/150 OF ATTIC AREA "
        "(1/300 W/ BALANCED HI-LO VENTING). PROVIDE BAFFLES AT EAVES.",
        "17. DWELLING UNIT SHALL BE PROVIDED WITH HEATING CAPABLE OF "
        "MAINTAINING 68 DEG F PER IRC R303.10.",
        "18. THESE DRAWINGS ARE A SAMPLE / STUDY SET PREPARED WITHOUT A "
        "SPECIFIC SITE. THEY MUST BE ADAPTED, VERIFIED AND SEALED BY A "
        "LICENSED DESIGN PROFESSIONAL FOR THE GOVERNING JURISDICTION "
        "BEFORE ANY PERMIT APPLICATION OR CONSTRUCTION.",
    ]
    colx = [11.4, 21.6]
    colw = 44  # chars
    import textwrap
    y = [16.4, 16.4]
    txt(axp, 11.4, 17.0, "GENERAL NOTES", size=10, weight="bold")
    for n in notes:
        lines = textwrap.wrap(n, colw)
        h = len(lines) * 0.30 + 0.22
        c = 0 if y[0] - h > 1.0 else 1
        for j, ln in enumerate(lines):
            txt(axp, colx[c], y[c] - j * 0.30, ln, size=5.6,
                color=DM if not ln.startswith(tuple("0123456789")) else LN)
        y[c] -= h
    pdf.savefig(fig)
    plt.close(fig)

def sheet_site(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "C-101")
    ipf = 0.1  # 1" = 10'
    ax = scaled_axes(fig, 2.0, 1.6, 26.0, 21.0, ipf, 45.0, 62.0)
    LOTW, LOTD = 90.0, 120.0
    # property lines: long-dash-short-dash
    rect(ax, 0, 0, LOTW, LOTD, lw=1.6, ls=(0, (8, 3, 2, 3)))
    corners = ["I.P. FND.", "I.P. FND.", "I.P. SET", "I.P. SET"]
    for (cx, cy), lab in zip([(0, 0), (LOTW, 0), (LOTW, LOTD), (0, LOTD)],
                             corners):
        ax.add_patch(Circle((cx, cy), 0.8, fill=False, ec=LN, lw=1.0, zorder=6))
        txt(ax, cx + (2 if cx == 0 else -2), cy + (2 if cy == 0 else -2), lab,
            size=5, ha="left" if cx == 0 else "right", color=DM)
    txt(ax, LOTW / 2, -3.5, "S 89°58'12\" W   90.00'", size=7, ha="center")
    txt(ax, LOTW / 2, LOTD + 2.2, "N 89°58'12\" E   90.00'", size=7,
        ha="center")
    txt(ax, -2.5, LOTD / 2, "N 00°01'48\" W   120.00'", size=7, ha="center",
        rot=90)
    txt(ax, LOTW + 2.5, LOTD / 2, "S 00°01'48\" E   120.00'", size=7,
        ha="center", rot=-90)
    # setbacks
    sb_f, sb_s, sb_r = 25.0, 10.0, 20.0
    rect(ax, sb_s, sb_f, LOTW - 2 * sb_s, LOTD - sb_f - sb_r, lw=0.8,
         ls=(0, (5, 4)), color=DM)
    txt(ax, LOTW / 2, sb_f + 1.0, "25' FRONT SETBACK", size=5.5, ha="center",
        color=DM)
    txt(ax, LOTW / 2, LOTD - sb_r - 2.4, "20' REAR SETBACK", size=5.5,
        ha="center", color=DM)
    txt(ax, sb_s + 1.2, LOTD / 2, "10' SIDE SETBACK", size=5.5, ha="center",
        rot=90, color=DM)
    txt(ax, LOTW - sb_s - 1.2, LOTD / 2, "10' SIDE SETBACK", size=5.5,
        ha="center", rot=-90, color=DM)
    # house footprint (front face at y=30 from front lot line)
    hx, hy = 15.0, 30.0
    rect(ax, hx, hy, W, D, lw=1.8, fill=True, fc="none")
    ax.add_patch(Rectangle((hx, hy), W, D, fill=False, ec=LN, lw=1.8, zorder=5))
    # roof ridge + slope arrows
    ax.plot([hx - 1.5, hx + W + 1.5], [hy + 16, hy + 16], color=DM, lw=0.9,
            ls=(0, (6, 3)), zorder=5)
    rect(ax, hx - 1.5, hy - 1.5, W + 3, D + 3, lw=0.7, color=DM, ls=(0, (2, 2)))
    txt(ax, hx + W / 2, hy + 16 + 1.4, "RIDGE", size=5, ha="center", color=DM)
    for ydir in (1, -1):
        yy0 = hy + 16
        ax.annotate("", xy=(hx + 30, yy0 + ydir * 11),
                    xytext=(hx + 30, yy0 + ydir * 4),
                    arrowprops=dict(arrowstyle="->", color=DM, lw=0.8))
        txt(ax, hx + 31.2, yy0 + ydir * 8, "5:12", size=5, color=DM)
    txt(ax, hx + W / 2, hy + D / 2 + 3.5, "PROPOSED ONE-STORY\nRESIDENCE",
        size=8, ha="center", va="center", weight="bold")
    txt(ax, hx + W / 2, hy + D / 2 - 4.0, "F.F.E. = 101.0'  (SLAB)", size=6,
        ha="center", color=DM)
    # porch + driveway + walk
    rect(ax, hx + 21, hy - 6, 8, 6, lw=1.0)
    txt(ax, hx + 25, hy - 3, "PORCH", size=5, ha="center", va="center",
        color=DM)
    rect(ax, hx + 2.0, 0, 18, hy, lw=1.0)
    txt(ax, hx + 11, 14, "CONC. DRIVEWAY", size=6, ha="center", rot=90,
        color=DM)
    ax.plot([hx + 23.5, hx + 23.5], [0, hy - 6], color=LN, lw=1.0)
    ax.plot([hx + 26.5, hx + 26.5], [0, hy - 6], color=LN, lw=1.0)
    txt(ax, hx + 25, 12, "WALK", size=5, ha="center", rot=90, color=DM)
    # utilities from street
    ax.plot([hx + 40, hx + 40], [-8, hy], color=DM, lw=0.7, ls=(0, (1, 3)))
    txt(ax, hx + 41, 10, "W / SS SERVICE", size=5, rot=90, color=DM)
    ax.plot([hx + 52, hx + 52], [-8, hy], color=DM, lw=0.7, ls=(0, (4, 2, 1, 2)))
    txt(ax, hx + 53, 10, "ELEC / COMM UG", size=5, rot=90, color=DM)
    # street
    ax.plot([-10, LOTW + 10], [-8, -8], color=LN, lw=1.4)
    ax.plot([-10, LOTW + 10], [-16, -16], color=LN, lw=1.4)
    txt(ax, LOTW / 2, -13.2, "FAIRVIEW LANE  (50' R.O.W.)", size=8, ha="center")
    ax.plot([-10, LOTW + 10], [-12, -12], color=DM, lw=0.8, ls=(0, (10, 6)))
    # trees
    for tx, ty in [(80, 100), (10, 105), (82, 12)]:
        ax.add_patch(Circle((tx, ty), 5.0, fill=False, ec=DM, lw=0.8,
                            ls=(0, (2, 2)), zorder=4))
        ax.add_patch(Circle((tx, ty), 0.6, fill=True, fc=DM, ec=DM, zorder=4))
    txt(ax, 80, 93.2, "EX. TREE (PROTECT)", size=4.6, ha="center", color=DM)
    # site data table (paper coords)
    rect(axp, 24.5, 15.5, 6.6, 6.4, lw=1.1)
    txt(axp, 27.8, 21.35, "SITE DATA", size=9, ha="center", weight="bold")
    axp.plot([24.5, 31.1], [21.05, 21.05], color=LN, lw=0.8)
    site = [("ZONING", "R-1 (VERIFY)"), ("LOT AREA", "10,800 SF / 0.248 AC"),
            ("FOOTPRINT", "1,920 SF"), ("PORCH", "48 SF"),
            ("LOT COVERAGE", "18.2 %  (MAX 35 %)"),
            ("BLDG. HEIGHT", "15'-8\"  (MAX 35')"),
            ("SETBACKS F/S/R", "25' / 10' / 20'"),
            ("DISTURBED AREA", "< 0.25 AC"),
            ("DATUM", "ASSUMED, T.B.M. EL. 100.00'")]
    for i, (k, v) in enumerate(site):
        y = 20.55 - i * 0.52
        txt(axp, 24.8, y, k, size=5.8, weight="bold")
        txt(axp, 27.6, y, v, size=5.6, color=DM)
    north_arrow(axp, 30.2, 13.4)
    scale_bar(axp, 24.6, 12.2, 0.1, (0, 10, 20, 40), 'SCALE: 1" = 10\'-0"')
    txt(axp, 2.0, 22.9, "SITE PLAN", size=12, weight="bold")
    txt(axp, 2.0, 22.45, "BOUNDARY & TOPO FROM SAMPLE DATA - FIELD VERIFY",
        size=5.5, color=DM)
    pdf.savefig(fig)
    plt.close(fig)

def sheet_foundation(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "S-101")
    ipf = 0.25
    ax = scaled_axes(fig, 1.2, 1.2, 30.4, 21.6, ipf, 30.0, 15.0)
    # slab edge / stem wall
    rect(ax, 0, 0, W, D, lw=1.8)
    rect(ax, EXT_T, EXT_T, W - 2 * EXT_T, D - 2 * EXT_T, lw=0.9)
    # footing (hidden) lines
    for off in (0.833, 1.5):
        rect(ax, -off + 0.25, -off + 0.25, W + 2 * off - 0.5, D + 2 * off - 0.5,
             lw=0.8, ls=(0, (5, 3)), color=DM)
    # interior thickened slabs under bearing walls
    for x in (22.0, 38.0):
        for off in (0.833,):
            ax.plot([x - off, x - off], [1, D - 1], color=DM, lw=0.8,
                    ls=(0, (5, 3)))
            ax.plot([x + off, x + off], [1, D - 1], color=DM, lw=0.8,
                    ls=(0, (5, 3)))
        txt(ax, x, D / 2 - 6, 'THICKENED SLAB 12" x 20"\nW/ (2) #4 CONT.',
            size=5, ha="center", rot=90, color=DM)
    # garage: curb + slab slope + control joints
    rect(ax, 21.6, EXT_T, 0.8, 21.8, lw=0.9)
    txt(ax, 22.0, 11.0, '6" CONC. CURB', size=5, rot=90, ha="center", color=DM,
        va="center")
    ax.annotate("", xy=(11, 2.5), xytext=(11, 8),
                arrowprops=dict(arrowstyle="->", color=DM, lw=0.9))
    txt(ax, 11.6, 5.2, 'SLOPE SLAB 1/8"/FT', size=5.5, rot=90, color=DM)
    for cj in ((11, EXT_T, 11, 22), (EXT_T, 11, 21.6, 11)):
        ax.plot([cj[0], cj[2]], [cj[1], cj[3]], color=DM, lw=0.7,
                ls=(0, (6, 4)))
    txt(ax, 6, 11.6, "C.J.", size=5, color=DM)
    # sawcut joints main slab
    for x in (38.0,):
        ax.plot([x, x], [EXT_T, D - EXT_T], color=DM, lw=0.6, ls=(0, (6, 4)))
    ax.plot([22.4, W - EXT_T], [16, 16], color=DM, lw=0.6, ls=(0, (6, 4)))
    txt(ax, 47, 16.5, "SAWCUT C.J. (TYP.)", size=5, color=DM)
    # garage door blockout + drops
    ax.plot([3.0, 19.0], [0.25, 0.25], color=LN, lw=2.2)
    txt(ax, 11.0, -1.3, 'DROP SLAB EDGE 1-1/2" AT O.H. DOOR', size=5,
        ha="center", color=DM)
    ax.plot([24.0, 31.0], [-0.15, -0.15], color=LN, lw=1.6)
    txt(ax, 27.5, -1.3, "PORCH SLAB", size=5, ha="center", color=DM)
    # slab labels
    txt(ax, 41, 6.5,
        '4" CONC. SLAB-ON-GRADE W/\n6x6-W1.4xW1.4 W.W.R. OR FIBER,\n'
        'OVER 6-MIL VAPOR RETARDER ON\n4" COMPACTED GRANULAR BASE',
        size=6.5, ha="center", va="center")
    txt(ax, 11, 15.5, 'GARAGE SLAB:\n4" CONC. W/ W.W.R.\nF.F. 100.5\'',
        size=6.5, ha="center", va="center")
    txt(ax, 30, 26.5, "F.F.E. 101.0'", size=7, ha="center", weight="bold")
    # anchor bolt note leader
    leader(ax, 52, 31.9, 49, 35.2,
           '1/2" DIA. A.B. @ 6\'-0" O.C. MAX., 7" EMBED,\n'
           'W/ 3"x3"x1/4" PLATE WASHERS - R403.1.6', ha="left")
    leader(ax, 5.0, 33.2, 2.0, 36.6,
           'CONT. FOOTING 16" W x 8" D\nW/ (2) #4 CONT., T.O.F. 24" MIN.\n'
           'BELOW FIN. GRADE', ha="left", dy=0)
    # holdown markers at garage door jambs
    for x in (2.6, 19.4):
        ax.add_patch(Polygon([(x - 0.6, -0.9), (x + 0.6, -0.9), (x, 0.2)],
                             closed=True, fill=False, ec=LN, lw=0.9, zorder=6))
    txt(ax, 21.5, -2.6, "PORTAL FRAME PER R602.10.6.2 W/ HOLDOWNS",
        size=5, ha="center", color=DM)
    # dims
    dimh(ax, 0, W, 0, -4.5)
    dimh(ax, 0, 22, 0, -3.2)
    dimh(ax, 22, 38, 0, -3.2)
    dimh(ax, 38, W, 0, -3.2)
    dimv(ax, 0, D, 0, -6.8)
    dimv(ax, 0, 22, 0, -5.6)
    dimv(ax, 22, D, 0, -5.6)
    txt(axp, 1.6, 22.9, "FOUNDATION PLAN", size=12, weight="bold")
    txt(axp, 1.6, 22.45,
        "SLAB-ON-GRADE W/ TURNED-DOWN PERIMETER STEM & CONT. FOOTINGS",
        size=5.5, color=DM)
    north_arrow(axp, 30.6, 21.6)
    scale_bar(axp, 26.0, 20.6, 0.25)
    pdf.savefig(fig)
    plt.close(fig)

def sheet_floor(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "A-101")
    ipf = 0.25
    ax = scaled_axes(fig, 1.2, 1.2, 30.4, 21.6, ipf, 30.0, 14.6)
    draw_plan_body(ax)
    draw_openings(ax)
    draw_fixtures(ax)
    # porch
    rect(ax, 21.0, -6.0, 8.0, 6.0, lw=1.0)
    txt(ax, 25.0, -3.0, "PORCH", size=6, ha="center", va="center", color=DM)
    for px in (21.8, 27.6):
        rect(ax, px, -5.4, 0.67, 0.67, lw=0.9)
    # section markers
    section_marker(ax, 30.0, 35.6, "A", "A-301", up=False)
    section_marker(ax, 30.0, -7.6, "A", "A-301", up=True)
    ax.plot([30, 30], [-5.6, -3.4], color=DM, lw=0.6, ls=(0, (8, 4)))
    ax.plot([30, 30], [33.6, 34.6], color=DM, lw=0.6, ls=(0, (8, 4)))
    # dimensions: front (below porch), sides, rear
    dimh(ax, 0, W, 0, -9.6)
    dimh(ax, 0, 22, 0, -8.4)
    dimh(ax, 22, 38, 0, -8.4)
    dimh(ax, 38, W, 0, -8.4)
    dimh(ax, 38, 49, 0, -7.2, size=5.5)
    dimh(ax, 49, 60, 0, -7.2, size=5.5)
    dimh(ax, 0, 8, D, 37.6, size=5.5)
    dimh(ax, 8, 22, D, 37.6, size=5.5)
    dimh(ax, 22, 34, D, 37.6, size=5.5)
    dimh(ax, 34, 38, D, 37.6, size=5.5)
    dimh(ax, 38, 46, D, 37.6, size=5.5)
    dimh(ax, 46, 60, D, 37.6, size=5.5)
    dimv(ax, 0, D, 0, -12.2)
    dimv(ax, 0, 22, 0, -11.0)
    dimv(ax, 22, D, 0, -11.0)
    dimv(ax, 0, 13, W, 63.6, size=5.5)
    dimv(ax, 13, 18, W, 63.6, size=5.5)
    dimv(ax, 18, 21, W, 63.6, size=5.5)
    dimv(ax, 21, D, W, 63.6, size=5.5)
    dimv(ax, 0, D, W, 64.9)
    # opening centerline location dims (innermost tier)
    for x1, x2 in ((0, 11), (11, 25), (25, 33), (33, 44), (44, 54.5),
                   (54.5, 60)):
        dimh(ax, x1, x2, 0, -6.2, size=4.8)
    for x1, x2 in ((0, 4.25), (4.25, 15), (15, 28), (28, 41), (41, 53),
                   (53, 60)):
        dimh(ax, x1, x2, D, 36.4, size=4.8)
    for y1, y2 in ((0, 18.3), (18.3, 27.25), (27.25, 32)):
        dimv(ax, y1, y2, 0, -9.8, size=4.8)
    for y1, y2 in ((0, 6), (6, 17.5), (17.5, 26.5), (26.5, 32)):
        dimv(ax, y1, y2, W, 62.4, size=4.8)
    txt(ax, 30, -14.6,
        "OPENING DIMS TO CENTERLINE  |  EXT. DIMS TO FACE OF SHEATHING  |  "
        "INT. DIMS TO FACE OF STUD", size=5, ha="center", color=DM)
    # key notes
    kn = [
        "1. 1/2\" GYP. BD. GARAGE SIDE OF COMMON WALLS - R302.6",
        "2. 20-MIN. SELF-CLOSING DOOR AT GARAGE - R302.5.1",
        "3. EGRESS WINDOW, SILL MAX. 44\" A.F.F. - R310",
        "4. ATTIC ACCESS 22\"x30\" MIN. W/ WEATHERSTRIP - R807",
        "5. DRYER EXHAUST TO EXTERIOR, 35' MAX. EQUIV. - M1502",
        "6. RANGE HOOD VENTED TO EXTERIOR - M1503",
        "7. TEMPERED GLAZING AT TUB/SHOWER - R308.4",
        "8. WH ON 18\" PLATFORM W/ IMPACT PROTECTION - M1307",
    ]
    rect(axp, 24.6, 1.0, 6.9, 3.4, lw=1.0)
    txt(axp, 25.0, 4.05, "KEY NOTES", size=7, weight="bold")
    for i, n in enumerate(kn):
        txt(axp, 24.9, 3.6 - i * 0.34, n, size=4.6, color=DM)
    # keynote bubbles on plan
    for (x, y, n) in [(20.0, 10.0, "1"), (6.5, 22.0, "2"), (44.0, 2.2, "3"),
                      (46.0, 15.5, "4"), (2.5, 28.3, "5"), (18.7, 28.6, "6"),
                      (57.5, 12.1, "7"), (20.2, 18.2, "8")]:
        ax.add_patch(Polygon([(x - 0.75, y), (x, y - 0.55), (x + 0.75, y),
                              (x, y + 0.55)], closed=True, fc=BG, ec=LN,
                             lw=0.8, zorder=7))
        txt(ax, x, y, n, size=4.8, ha="center", va="center", z=8)
    txt(axp, 1.6, 22.9, "FLOOR PLAN", size=12, weight="bold")
    txt(axp, 1.6, 22.45,
        'EXT. WALLS 2x6 @ 16" O.C.  |  INT. WALLS 2x4 @ 16" O.C.  |  '
        'CLG. HT. 9\'-0" U.N.O.', size=5.5, color=DM)
    north_arrow(axp, 30.6, 21.6)
    scale_bar(axp, 26.0, 20.6, 0.25)
    pdf.savefig(fig)
    plt.close(fig)

# ------------------------------------------------------------- elevations ---
PLATE, RIDGE = 9.0, 9.0 + 16 * 5 / 12  # 15.667
OH = 1.5

def elev_window(ax, x, sill, w, head=6.67, lites=True):
    h = head - sill
    rect(ax, x, sill, w, h, lw=1.1)
    rect(ax, x + 0.15, sill + 0.15, w - 0.3, h - 0.3, lw=0.6, color=DM)
    if lites:
        ax.plot([x + w / 2, x + w / 2], [sill + 0.15, head - 0.15], color=DM,
                lw=0.55)
        ax.plot([x + 0.15, x + w - 0.15], [(sill + head) / 2,
                (sill + head) / 2], color=DM, lw=0.55)
    ax.plot([x - 0.2, x + w + 0.2], [sill - 0.08, sill - 0.08], color=LN,
            lw=0.9)

def grade_hatch(ax, x0, x1, y=0.0, step=1.8):
    ax.plot([x0, x1], [y, y], color=LN, lw=1.6, zorder=5)
    xx = x0
    while xx < x1:
        ax.plot([xx, xx - 0.9], [y, y - 0.55], color=DM, lw=0.6, zorder=5)
        xx += step

def elev_level_line(ax, x0, x1, y, label, elv):
    ax.plot([x0, x1], [y, y], color=DM, lw=0.6, ls=(0, (8, 4)), zorder=4)
    ax.add_patch(Polygon([(x1 + 0.2, y), (x1 + 1.2, y + 0.45),
                          (x1 + 1.2, y - 0.45)], closed=True, fill=False,
                         ec=LN, lw=0.7, zorder=6))
    txt(ax, x1 + 1.5, y + 0.15, label, size=5.2)
    txt(ax, x1 + 1.5, y - 0.55, elv, size=5.2, color=DM)

def siding(ax, x0, x1, y0, y1, step=0.667):
    y = y0 + step
    while y < y1:
        ax.plot([x0, x1], [y, y], color=FD, lw=0.35, zorder=2)
        y += step

def roof_lines(ax, x0, x1, y0, y1, step=0.55):
    y = y0 + step
    while y < y1:
        ax.plot([x0, x1], [y, y], color=FD, lw=0.35, zorder=2)
        y += step

def sheet_elev_front_rear(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "A-201")
    ipf = 0.25
    FF = 0.5  # finish floor above grade
    for row, which in ((12.3, "front"), (1.1, "rear")):
        ax = scaled_axes(fig, 1.4, row, 30.0, 10.4, ipf, 30.0, 8.2)
        # wall body
        rect(ax, 0, FF, W, PLATE, lw=1.4)
        siding(ax, 0, W, FF, PLATE + FF)
        # roof band (gable ridge parallel to view)
        rect(ax, -OH, PLATE + FF, W + 2 * OH, 0.6, lw=1.1)   # fascia
        rect(ax, -OH, PLATE + FF + 0.6, W + 2 * OH,
             RIDGE - PLATE - 0.6, lw=1.2)
        roof_lines(ax, -OH, W + OH, PLATE + FF + 0.6, RIDGE + FF)
        ax.plot([-OH, W + OH], [RIDGE + FF, RIDGE + FF], color=LN, lw=1.6)
        if which == "front":
            # garage door 16x7 with panels
            gx = 3.0
            rect(ax, gx, FF, 16, 7, lw=1.2)
            for i in range(1, 4):
                ax.plot([gx, gx + 16], [FF + 7 * i / 4, FF + 7 * i / 4],
                        color=DM, lw=0.6)
            for i in range(1, 4):
                ax.plot([gx + 4 * i, gx + 4 * i], [FF, FF + 7], color=FD,
                        lw=0.5)
            # porch: posts + gable
            for px in (21.6, 28.1):
                rect(ax, px, FF, 0.67, 8 - FF + 0.5, lw=1.0)
            rect(ax, 20.9, FF + 8, 8.6, 0.5, lw=1.0)         # beam
            ax.add_patch(Polygon([(20.6, FF + 8.5), (29.6, FF + 8.5),
                                  (25.1, FF + 8.5 + 4.5 * 5 / 12)],
                                 closed=True, fill=False, ec=LN, lw=1.2,
                                 zorder=6))
            # entry door
            rect(ax, 23.5, FF, 3.0, 6.67, lw=1.2)
            rect(ax, 23.8, FF + 0.3, 2.4, 6.07, lw=0.6, color=DM)
            ax.plot([24.7, 24.7], [FF + 0.3, FF + 6.37], color=DM, lw=0.5)
            elev_window(ax, 31.5, FF + 2.67, 3.0, head=FF + 6.67)
            elev_window(ax, 42.0, FF + 2.5, 4.0, head=FF + 7.5)
            elev_window(ax, 52.5, FF + 2.5, 4.0, head=FF + 7.5)
            grade_hatch(ax, -6, W + 6)
            title = "FRONT (SOUTH) ELEVATION"
            leader(ax, 30, RIDGE + FF - 0.2, 22, RIDGE + FF + 1.6,
                   "ARCH. COMP. SHINGLES OVER SYNTH.\nUNDERLAYMENT - "
                   "ICE & WATER AT EAVES", ha="right")
            leader(ax, 47.5, 5.2, 47.5, 10.9,
                   'FIBER-CEMENT LAP SIDING, 7" EXP.,\nOVER W.R.B. - R703',
                   ha="left")
            leader(ax, 11, 3.5, 6.5, 9.4, "", ha="left")
            txt(ax, 4.2, 9.8, "16' x 7' O.H. SECTIONAL DOOR", size=5.8)
        else:
            # rear: mirror x
            def mx(x):
                return W - x
            for cxx, wdt, sill, hd in [(mx(4.25), 2.5, 4.0, 6.67),
                                       (mx(15.0), 3.0, 4.0, 6.67),
                                       (mx(41.0), 2.0, 4.5, 6.67),
                                       (mx(53.0), 4.0, 2.5, 7.5)]:
                elev_window(ax, cxx - wdt / 2, FF + sill, wdt, head=FF + hd)
            # slider
            rect(ax, mx(31.0), FF, 6.0, 6.67, lw=1.2)
            ax.plot([mx(28.0), mx(28.0)], [FF, FF + 6.67], color=DM, lw=0.8)
            rect(ax, mx(30.7), FF + 0.25, 2.6, 6.17, lw=0.6, color=DM)
            rect(ax, mx(27.9), FF + 0.25, 2.6, 6.17, lw=0.6, color=DM)
            grade_hatch(ax, -6, W + 6)
            title = "REAR (NORTH) ELEVATION"
            leader(ax, mx(28), 7.6, mx(20.5), 10.6,
                   "6'-0\" SLIDING GLASS DOOR,\nTEMPERED - R308.4", ha="left")
        elev_level_line(ax, -4, W + 2, FF, "FIN. FLOOR", "EL. 101.0'")
        elev_level_line(ax, -4, W + 2, FF + PLATE, "T.O. PLATE", "EL. 110.0'")
        elev_level_line(ax, -4, W + 2, FF + RIDGE, "RIDGE", "EL. 116.7'")
        dimv(ax, FF, FF + PLATE, -OH, -7.0, size=5.5)
        dimv(ax, FF + PLATE, FF + RIDGE, -OH, -7.0, size=5.5)
        txt(ax, 0, -2.6, title, size=10, weight="bold")
        txt(ax, 0.2, -3.9, 'SCALE: 1/4" = 1\'-0"', size=6, color=DM)
    pdf.savefig(fig)
    plt.close(fig)

def sheet_elev_sides(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "A-202")
    ipf = 0.25
    FF = 0.5
    for row, which in ((12.3, "left"), (1.1, "right")):
        ax = scaled_axes(fig, 1.4, row, 30.0, 10.4, ipf, 16.0, 8.2)
        # gable end: wall + triangle
        rect(ax, 0, FF, D, PLATE, lw=1.4)
        siding(ax, 0, D, FF, PLATE + FF)
        apex = (16.0, FF + RIDGE)
        ax.add_patch(Polygon([(-OH, FF + PLATE), (D + OH, FF + PLATE),
                              (D + OH, FF + PLATE + 0.45),
                              (apex[0], apex[1] + 0.45), (-OH, FF + PLATE +
                              0.45)], closed=False, fill=False, ec="none"))
        # rake lines
        for dy in (0, 0.45):
            ax.plot([-OH, apex[0]], [FF + PLATE + dy, apex[1] + dy], color=LN,
                    lw=1.3)
            ax.plot([apex[0], D + OH], [apex[1] + dy, FF + PLATE + dy],
                    color=LN, lw=1.3)
        ax.plot([-OH, -OH], [FF + PLATE, FF + PLATE + 0.45], color=LN, lw=1.1)
        ax.plot([D + OH, D + OH], [FF + PLATE, FF + PLATE + 0.45], color=LN,
                lw=1.1)
        # gable siding
        for yy in [FF + PLATE + i * 0.667 for i in range(1, 11)]:
            half = (apex[1] - yy) * 12 / 5 if yy < apex[1] else 0
            if half > 0:
                ax.plot([apex[0] - half, apex[0] + half], [yy, yy], color=FD,
                        lw=0.35, zorder=2)
        ax.plot([0, 0], [FF, FF + PLATE], color=LN, lw=1.4)
        # gable vent
        gv = Polygon([(16, FF + PLATE + 4.4), (17.5, FF + PLATE + 2.9),
                      (14.5, FF + PLATE + 2.9)], closed=True, fill=False,
                     ec=LN, lw=0.9, zorder=6)
        ax.add_patch(gv)
        txt(ax, 16, FF + PLATE + 1.9, "GABLE VENT", size=4.6, ha="center",
            color=DM)
        if which == "left":
            # openings on x=0 wall: service door y 17-19.67, laundry win y26-28.5
            rect(ax, 17.0, FF, 2.67, 6.67, lw=1.1)
            rect(ax, 17.3, FF + 0.3, 2.07, 6.07, lw=0.6, color=DM)
            elev_window(ax, 26.0, FF + 4.0, 2.5, head=FF + 6.67)
            title = "LEFT (WEST) ELEVATION"
            leader(ax, 5, FF + PLATE + 2.0, 3.2, FF + PLATE + 4.6,
                   "5:12 ROOF PITCH,\n18\" OVERHANGS (TYP.)", ha="left")
            slope_x, slope_y = 6.5, FF + PLATE + 1.1
        else:
            for cyy, wdt, sill, hd in [(6.0, 4.0, 2.5, 7.5),
                                       (17.5, 2.0, 4.5, 6.67),
                                       (26.5, 4.0, 2.5, 7.5)]:
                elev_window(ax, cyy - wdt / 2, FF + sill, wdt, head=FF + hd)
            title = "RIGHT (EAST) ELEVATION"
            slope_x, slope_y = 6.5, FF + PLATE + 1.1
        # slope indicator
        ax.plot([slope_x, slope_x + 2.4], [slope_y, slope_y + 1.0], color=LN,
                lw=1.0)
        ax.plot([slope_x, slope_x + 2.4], [slope_y, slope_y], color=LN, lw=0.7)
        ax.plot([slope_x + 2.4, slope_x + 2.4], [slope_y, slope_y + 1.0],
                color=LN, lw=0.7)
        txt(ax, slope_x + 1.1, slope_y - 0.75, "12", size=5, ha="center")
        txt(ax, slope_x + 3.0, slope_y + 0.55, "5", size=5)
        grade_hatch(ax, -6, D + 6)
        elev_level_line(ax, -4, D + 2, FF, "FIN. FLOOR", "EL. 101.0'")
        elev_level_line(ax, -4, D + 2, FF + PLATE, "T.O. PLATE", "EL. 110.0'")
        elev_level_line(ax, -4, D + 2, FF + RIDGE, "RIDGE", "EL. 116.7'")
        dimv(ax, FF, FF + PLATE, -OH, -7.0, size=5.5)
        dimv(ax, FF + PLATE, FF + RIDGE, -OH, -7.0, size=5.5)
        txt(ax, 0, -2.6, title, size=10, weight="bold")
        txt(ax, 0.2, -3.9, 'SCALE: 1/4" = 1\'-0"', size=6, color=DM)
        # downspouts
        for dsx in (0.3, D - 0.9):
            rect(ax, dsx, FF, 0.55, PLATE, lw=0.6, color=FD)
    pdf.savefig(fig)
    plt.close(fig)

def sheet_section(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "A-301")
    # ---- building section, 1/2" = 1'
    ipf = 0.5
    ax = scaled_axes(fig, 1.0, 8.6, 21.5, 14.2, ipf, 16.0, 8.6)
    FF = 0.0
    # footings + stem
    for x0 in (-EXT_T, D):  # section cuts across depth D=32
        pass
    def footing(cx):
        rect(ax, cx - 0.667, -2.0, 1.333, 0.667, lw=1.1)
        rect(ax, cx - 0.25, -1.333, 0.5, 1.333, lw=1.1)
    footing(0.25)
    footing(D - 0.25)
    # slab
    rect(ax, 0, -0.333, D, 0.333, lw=1.1)
    ax.plot([0, D], [0, 0], color=LN, lw=1.3)
    # grade
    grade_hatch(ax, -5, -0.6, y=-0.5)
    grade_hatch(ax, D + 0.6, D + 5, y=-0.5)
    # walls
    for cx in (0.25, D - 0.25):
        rect(ax, cx - 0.25, 0, 0.5, PLATE, lw=1.1)
    # interior walls at y=8 and y=22 (great room between)
    for cx in (8.0, 22.0):
        rect(ax, cx - 0.16, 0, 0.32, PLATE, lw=0.8, color=DM)
    # ceiling
    ax.plot([0, D], [PLATE, PLATE], color=LN, lw=1.0)
    # roof: gable apex over y=16
    apex = (16.0, RIDGE)
    for dy in (0, 0.4):
        ax.plot([-OH, apex[0]], [PLATE + dy, apex[1] + dy], color=LN, lw=1.3)
        ax.plot([apex[0], D + OH], [apex[1] + dy, PLATE + dy], color=LN, lw=1.3)
    # truss webs (schematic)
    def chord_h(x):
        return PLATE + (apex[1] - PLATE) * (1 - abs(x - 16) / 17.5)
    for xx in range(2, 31, 4):
        ax.plot([xx, xx], [PLATE, chord_h(xx) - 0.15], color=FD, lw=0.6)
        xt = min(xx + 3.2, 16) if xx < 16 else max(xx - 3.2, 16)
        ax.plot([xx, xt], [PLATE, chord_h(xt) - 0.15], color=FD, lw=0.5)
    # insulation squiggle in ceiling
    xx = 0.6
    while xx < D - 0.8:
        ax.add_patch(Arc((xx, PLATE + 0.42), 0.7, 0.8, theta1=0, theta2=180,
                         ec=DM, lw=0.5, zorder=3))
        xx += 0.7
    # room labels
    for (cx, name) in [(4.0, "OFFICE"), (15.0, "GREAT ROOM"), (27.0, "DINING")]:
        txt(ax, cx, 4.5, name, size=7, ha="center", weight="bold")
    txt(ax, 16, PLATE + 3.4, "PRE-ENG. WOOD TRUSSES @ 24\" O.C.", size=6,
        ha="center", color=DM)
    # level lines + annotations
    elev_level_line(ax, -3, D + 1.2, 0, "FIN. FLOOR", "EL. 101.0'")
    elev_level_line(ax, -3, D + 1.2, PLATE, "T.O. PLATE", "EL. 110.0'")
    elev_level_line(ax, -3, D + 1.2, RIDGE, "RIDGE", "EL. 116.7'")
    dimv(ax, 0, PLATE, 0, -4.4, label="9'-0\" CLG.")
    leader(ax, 8, RIDGE - 2.2, 4.5, RIDGE + 0.8,
           "R-60 BLOWN INSUL. - BAFFLES AT EAVES,\nVENT 1/300 BALANCED - R806",
           ha="left")
    leader(ax, D - 0.4, 5.5, D + 2.6, 6.8,
           '2x6 @ 16" O.C. W/ R-20 BATT +\n1" R-5 CONT. EXT. INSUL.',
           ha="left")
    leader(ax, D - 0.15, -1.6, D + 2.6, -2.4,
           'PERIMETER SLAB EDGE INSUL.\nR-10 TO 2\'-0" - IECC R402',
           ha="left")
    txt(ax, 0, -6.3, "BUILDING SECTION  A-A", size=11, weight="bold")
    txt(ax, 0.1, -7.4, 'SCALE: 1/2" = 1\'-0"  |  CUT AT GREAT ROOM, '
        'LOOKING WEST', size=6, color=DM)

    # ---- typical wall section, 1" = 1'
    ipf2 = 1.0
    ax2 = scaled_axes(fig, 23.2, 1.4, 8.0, 21.4, ipf2, 2.0, 6.2)
    # footing
    rect(ax2, -0.667, -2.667, 1.333, 0.667, lw=1.2)
    rect(ax2, -0.25, -2.0, 0.5, 2.0, lw=1.2)
    # slab + base
    rect(ax2, 0.25, -0.333, 3.4, 0.333, lw=1.1)
    ax2.plot([0.25, 3.65], [-0.583, -0.583], color=DM, lw=0.6, ls=(0, (2, 2)))
    # wall: plates, studs, sheathing, siding
    rect(ax2, -0.25, 0, 0.5, 9.0, lw=1.2)
    ax2.plot([-0.32, -0.32], [0, 9.0], color=DM, lw=0.7)   # sheathing
    ax2.plot([-0.45, -0.45], [-0.4, 9.0], color=LN, lw=0.9)  # siding face
    for yy in (0.125, 8.75, 8.9):
        ax2.plot([-0.25, 0.25], [yy, yy], color=DM, lw=0.6)
    # ceiling + roof slope
    ax2.plot([0.25, 3.8], [9.0, 9.0], color=LN, lw=0.9)
    ax2.plot([-1.5, 3.8], [9.0 + (-1.5 - (-0.25)) * 0, 9.0], lw=0)
    ax2.plot([-1.5, 3.8], [9.4 - 1.25 * 5 / 12 + 0, 9.4 + 3.55 * 5 / 12],
             color=LN, lw=1.2)
    ax2.plot([-1.5, 3.8], [9.8 - 1.25 * 5 / 12, 9.8 + 3.55 * 5 / 12],
             color=LN, lw=1.2)
    ax2.plot([-1.5, -1.5], [9.4 - 1.25 * 5 / 12, 9.8 - 1.25 * 5 / 12],
             color=LN, lw=1.0)
    xx = 0.5
    while xx < 3.6:
        ax2.add_patch(Arc((xx, 9.3), 0.5, 0.55, theta1=0, theta2=180, ec=DM,
                          lw=0.5, zorder=3))
        xx += 0.5
    ann = [
        (3.2, 10.9, "ARCH. COMP. SHINGLES ON SYNTH. U/L\nON 7/16\" OSB ROOF SHTG."),
        (3.2, 9.55, "ENERGY HEEL TRUSS @ 24\" O.C.\nR-60 BLOWN INSULATION"),
        (-1.5, 9.15, "VENTED ALUM. SOFFIT + BAFFLE"),
        (-0.5, 7.2, 'FIBER-CEMENT SIDING ON W.R.B. ON\n7/16" OSB ON 1" R-5 CI'),
        (-0.5, 5.0, '2x6 STUDS @ 16" O.C. W/ R-20 BATT,\n1/2" GYP. BD. INT.'),
        (0.3, 3.0, 'SILL SEALER + P.T. SILL PLATE W/\n1/2" A.B. @ 6\'-0" O.C. - R403.1.6'),
        (1.8, -0.2, '4" CONC. SLAB ON 6-MIL V.R.\nON 4" GRANULAR BASE'),
        (0.4, -1.5, 'R-10 RIGID EDGE INSUL. TO 2\'-0"'),
        (0.2, -2.5, 'CONT. CONC. FOOTING 16"x8"\nW/ (2) #4 CONT. - T.O.F. 24" MIN.\nBELOW GRADE (FROST)'),
    ]
    for x_, y_, s_ in ann:
        side = "left" if x_ >= 0.3 else "left"
        leader(ax2, min(x_, 3.6) if x_ > 3 else x_, y_, 3.9, y_, s_, ha="left",
               size=5.4)
    grade_hatch(ax2, -3.4, -0.45, y=-0.4, step=0.9)
    txt(ax2, -3.2, -3.9, "TYPICAL WALL SECTION", size=10, weight="bold")
    txt(ax2, -3.1, -4.7, 'SCALE: 1" = 1\'-0"', size=6, color=DM)
    pdf.savefig(fig)
    plt.close(fig)

def sheet_schedules(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "A-601")
    def table(x, y, title, cols, widths, rows, rh=0.52):
        w = sum(widths)
        txt(axp, x, y + 0.25, title, size=10, weight="bold")
        h = rh * (len(rows) + 1)
        rect(axp, x, y - h, w, h, lw=1.2)
        # header
        rect(axp, x, y - rh, w, rh, lw=0.8, fill=True, fc=LN)
        cx = x
        for c, cw in zip(cols, widths):
            txt(axp, cx + 0.08, y - rh + 0.17, c, size=5.6, color=BG,
                weight="bold")
            cx += cw
        for i in range(1, len(rows) + 1):
            axp.plot([x, x + w], [y - rh * (i + 1), y - rh * (i + 1)],
                     color=DM, lw=0.5)
        cx = x
        for cw in widths[:-1]:
            cx += cw
            axp.plot([cx, cx], [y - h, y], color=DM, lw=0.5)
        for i, r in enumerate(rows):
            cx = x
            for v, cw in zip(r, widths):
                txt(axp, cx + 0.08, y - rh * (i + 2) + 0.17, v, size=5.4,
                    color=LN)
                cx += cw
        return y - h
    wcols = ["MK", "QTY", "R.O. SIZE (WxH)", "TYPE / OPER.", "GLAZING",
             "U-FCTR", "EGRESS", "REMARKS"]
    wwid = [0.7, 0.7, 2.3, 2.6, 2.4, 1.0, 1.0, 4.3]
    wrows = [
        ["A", "2", '3\'-0" x 4\'-0"', "SINGLE-HUNG, VINYL", "DBL. LOW-E, ARGON",
         "0.30", "-", "KITCHEN / OFFICE"],
        ["B", "5", '4\'-0" x 5\'-0"', "SINGLE-HUNG, VINYL", "DBL. LOW-E, ARGON",
         "0.30", "YES", 'NET CLR. 44.5"W x 26.6"H = 8.2 SF > 5.7, SILL 30" '
         '< 44" - R310'],
        ["C", "2", '2\'-6" x 2\'-8"', "SLIDER, VINYL", "DBL. LOW-E",
         "0.30", "-", "LAUNDRY"],
        ["D", "2", '2\'-0" x 2\'-2"', "SLIDER, VINYL", "DBL. LOW-E, OBSCURE",
         "0.30", "-", "BATHS - TEMPERED WHERE REQ'D - R308.4"],
    ]
    y2 = table(1.4, 21.8, "WINDOW SCHEDULE", wcols, wwid, wrows)
    dcols = ["MK", "QTY", "SIZE (WxHxTHK)", "TYPE", "MATERIAL", "RATING",
             "HDWE", "REMARKS"]
    dwid = [0.7, 0.7, 2.6, 2.9, 2.3, 1.3, 1.3, 3.2]
    drows = [
        ["1", "1", '3\'-0" x 6\'-8" x 1-3/4"', "EXT. ENTRY, INSUL.",
         "FBGL., FACT. FIN.", "-", "ENTRY", 'LANDING BOTH SIDES - R311.3'],
        ["2", "1", '6\'-0" x 6\'-8"', "SLIDING GLASS", "VINYL / TEMP. GLASS",
         "-", "LOCK", "TEMPERED - R308.4"],
        ["3", "1", '2\'-8" x 6\'-8" x 1-3/4"', "EXT. SERVICE", "STEEL, INSUL.",
         "-", "ENTRY", "GARAGE SERVICE DOOR"],
        ["4", "1", '16\'-0" x 7\'-0"', "OVERHEAD SECTIONAL", "STEEL, INSUL.",
         "-", "OPENER", "AUTO-REVERSE OPENER - UL 325"],
        ["5", "1", '2\'-8" x 6\'-8" x 1-3/8"', "SWING, SELF-CLOSING",
         "SOLID CORE", "20-MIN.", "PASSAGE", "HOUSE-GARAGE - R302.5.1"],
        ["6", "7", '2\'-8" x 6\'-8" x 1-3/8"', "SWING", "HOLLOW CORE, PTD.",
         "-", "PRIV/PASS", "BEDROOMS & BATHS PRIVACY SETS"],
        ["7", "2", '2\'-4" x 6\'-8" x 1-3/8"', "SWING", "HOLLOW CORE, PTD.",
         "-", "PASSAGE", "POWDER / PANTRY"],
        ["8", "2", '2\'-0" x 6\'-8" x 1-3/8"', "SWING / LOUVER",
         "HOLLOW CORE, PTD.", "-", "PASSAGE", "LINEN / W.I.C."],
    ]
    y3 = table(1.4, y2 - 1.1, "DOOR SCHEDULE", dcols, dwid, drows)
    fcols = ["ROOM", "FLOOR", "BASE", "WALLS", "CEILING", "CLG. HT.", "REMARKS"]
    fwid = [2.2, 2.1, 1.4, 2.4, 2.0, 1.2, 3.7]
    frows = [
        ["FOYER / GREAT / DINING", "ENG. WOOD", "WD. 3-1/4\"", "GYP. BD., PTD.",
         "GYP. BD., PTD.", '9\'-0"', "-"],
        ["KITCHEN / LAUNDRY", "LVT", "WD.", "GYP. BD., PTD.", "GYP. BD.",
         '9\'-0"', "SEMI-GLOSS AT WET WALLS"],
        ["BEDROOMS / HALL", "CARPET", "WD.", "GYP. BD., PTD.", "GYP. BD.",
         '9\'-0"', "-"],
        ["BATHS / PWDR.", "PORC. TILE", "TILE", "GYP. BD. / TILE",
         "M.R. GYP. BD.", '9\'-0"', "CEMENT BD. AT TUB/SHWR. - R702.4"],
        ["GARAGE", "SEALED CONC.", "-", '1/2" GYP. BD.', '1/2" GYP. BD.',
         "SLOPES", "SEPARATION PER R302.6"],
    ]
    table(1.4, y3 - 1.1, "ROOM FINISH SCHEDULE", fcols, fwid, frows)
    # abbreviations
    ab = [("A.B.", "ANCHOR BOLT"), ("A.F.F.", "ABOVE FIN. FLOOR"),
          ("C.J.", "CONTROL JOINT"), ("CI", "CONT. INSULATION"),
          ("CONC.", "CONCRETE"), ("F.F.E.", "FIN. FLOOR ELEV."),
          ("GYP. BD.", "GYPSUM BOARD"), ("O.C.", "ON CENTER"),
          ("O.H.", "OVERHEAD"), ("P.T.", "PRESSURE TREATED"),
          ("R.O.", "ROUGH OPENING"), ("T.O.F.", "TOP OF FOOTING"),
          ("U.N.O.", "UNLESS NOTED OTHERWISE"), ("V.R.", "VAPOR RETARDER"),
          ("W.R.B.", "WEATHER-RESISTIVE BARRIER"), ("W.W.R.", "WELDED WIRE REINF.")]
    rect(axp, 20.5, 1.2, 10.8, 4.6, lw=1.1)
    txt(axp, 20.8, 5.35, "ABBREVIATIONS", size=8, weight="bold")
    for i, (k, v) in enumerate(ab):
        col = i // 8
        y = 4.85 - (i % 8) * 0.44
        txt(axp, 20.8 + col * 5.4, y, k, size=5.4, weight="bold")
        txt(axp, 22.1 + col * 5.4, y, v, size=5.2, color=DM)
    pdf.savefig(fig)
    plt.close(fig)

def sheet_electrical(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "E-101")
    ipf = 0.25
    ax = scaled_axes(fig, 1.2, 1.2, 30.4, 21.6, ipf, 30.0, 14.6)
    draw_plan_body(ax, faint=True)
    draw_openings(ax, with_tags=False)
    c = LN
    def recep(x, y, kind=""):
        ax.add_patch(Circle((x, y), 0.42, fill=False, ec=c, lw=0.9, zorder=7))
        ax.plot([x - 0.75, x - 0.42], [y, y], color=c, lw=0.9, zorder=7)
        ax.plot([x + 0.42, x + 0.75], [y, y], color=c, lw=0.9, zorder=7)
        if kind:
            txt(ax, x, y - 0.95, kind, size=3.9, ha="center", color=DM)
    def light(x, y, r=0.55, fan=False):
        ax.add_patch(Circle((x, y), r, fill=False, ec=c, lw=0.9, zorder=7))
        for a in range(45, 360, 90):
            ax.plot([x + r * math.cos(math.radians(a)),
                     x + (r + 0.35) * math.cos(math.radians(a))],
                    [y + r * math.sin(math.radians(a)),
                     y + (r + 0.35) * math.sin(math.radians(a))],
                    color=c, lw=0.8, zorder=7)
        if fan:
            txt(ax, x, y, "F", size=5, ha="center", va="center", z=8)
    def switch(x, y, n=""):
        txt(ax, x, y, f"$S{n}$", size=7, ha="center", va="center", z=8,
            family="serif")
    def sd(x, y, co=False):
        ax.add_patch(Circle((x, y), 0.55, fill=False, ec=c, lw=0.9, zorder=7))
        txt(ax, x, y, "S", size=5, ha="center", va="center", z=8)
        if co:
            txt(ax, x + 0.05, y - 1.05, "CO", size=4, ha="center", color=DM)
    def leg(x0, y0, x1, y1, rad=0.25):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="-", color=DM, lw=0.7,
                                    ls=(0, (2, 2)),
                                    connectionstyle=f"arc3,rad={rad}"),
                    zorder=6)
    # lights
    light(30, 15, fan=True)          # great room fan
    light(15, 27)                    # kitchen
    light(12.5, 26.1, r=0.3); light(17.5, 26.1, r=0.3)  # island pendants
    light(28, 27)                    # dining
    light(4, 27)                     # laundry
    light(25, 4)                     # foyer
    light(33, 4)                     # office
    light(43.5, 6.5, fan=True)       # bed 2
    light(54.5, 6.5, fan=True)       # bed 3
    light(46, 15.5)                  # hall
    light(57, 17)                    # bath 2
    light(42, 28)                    # primary bath
    light(53, 26.5, fan=True)        # primary
    light(42, 21, r=0.4)             # wic
    light(36, 24.5, r=0.4)           # pwdr
    light(11, 11); light(11, 17, r=0.55)  # garage
    light(25, -3, r=0.4)             # porch
    # receptacles (selection; typ. per NEC 210.52)
    for x, y in [(24, 0.8), (36, 0.8), (40, 0.8), (47, 0.8), (51, 0.8),
                 (58, 0.8), (59.2, 5), (59.2, 10), (59.2, 24), (59.2, 29),
                 (40, 31.2), (48, 31.2), (57, 31.2), (23, 31.2), (33, 31.2),
                 (23, 12), (23, 20), (37, 10), (37, 18), (39, 3), (44, 12.2),
                 (50, 12.2), (55, 12.2), (48, 22), (58, 22)]:
        recep(x, y)
    for x, y, k in [(10, 30.8, "GFCI"), (14, 28.6, "GFCI"), (17, 28.6, "GFCI"),
                    (15, 25.2, "GFCI"), (1.2, 28, "GFCI"), (5, 21.4, "GFCI"),
                    (11, 1.2, "GFCI"), (16, 21.4, "GFCI"),
                    (55.5, 14, "GFCI"), (40, 26.5, "GFCI"),
                    (36.8, 23, "GFCI"), (25, -1.2, "WP")]:
        recep(x, y, k)
    txt(ax, 19.2, 30.2, "RANGE\n50A-240V", size=4, ha="center", color=DM)
    txt(ax, 4.4, 28.6, "DRYER\n30A-240V", size=4, ha="center", color=DM)
    # switches + legs
    switch(26.8, 1.4, "3"); leg(26.8, 1.6, 25, 3.6)
    switch(23.3, 8.9, "3"); leg(23.3, 9.1, 25, 4.4, rad=-0.3)
    leg(23.3, 9.1, 29.6, 14.6)
    switch(29.2, 2.0); leg(29.2, 2.2, 32.7, 3.7)
    switch(21.2, 23.2, "3"); leg(21.2, 23.4, 15, 26.7)
    switch(33.2, 23.2); leg(33.2, 23.4, 28.3, 26.7, rad=-0.25)
    switch(8.9, 24.0); leg(8.9, 24.2, 4.4, 26.7)
    switch(1.4, 19.0, "3"); leg(1.4, 19.0, 10.7, 11.4, rad=-0.3)
    switch(20.6, 21.4, "3"); leg(20.6, 21.2, 11.3, 17.4)
    switch(42.3, 12.4); leg(42.3, 12.6, 43.4, 6.9)
    switch(55.2, 12.4); leg(55.2, 12.6, 54.6, 6.9)
    switch(38.9, 14.0, "3"); leg(38.9, 14.2, 45.6, 15.4)
    switch(54.6, 16.2); leg(54.6, 16.4, 56.6, 16.9)
    switch(52.6, 21.8); leg(52.6, 22.0, 53, 26.1)
    switch(46.6, 27.0); leg(46.6, 27.2, 42.4, 27.9)
    switch(46.5, 22.6); leg(46.5, 22.7, 42.3, 21.1)
    switch(36.5, 22.4); leg(36.5, 22.6, 36, 24.1)
    switch(26.6, 0.9); leg(26.6, 0.7, 25.2, -2.7, rad=-0.3)
    # smoke/CO
    sd(43.5, 3.5); sd(54.5, 3.5)
    sd(47, 16, co=True)
    sd(30, 18.5, co=True)
    sd(51.5, 24, )
    # panel + meter
    rect(ax, 0.55, 14.2, 0.5, 2.4, lw=1.1)
    txt(ax, 1.8, 15.4, "200A\nPANEL", size=4.5, va="center", color=DM)
    txt(ax, -1.6, 15.4, "METER", size=4.5, ha="center", rot=90, color=DM)
    # legend
    rect(axp, 24.6, 1.0, 6.9, 5.0, lw=1.0)
    txt(axp, 25.0, 5.6, "ELECTRICAL LEGEND", size=7, weight="bold")
    items = [
        ("recep", "DUPLEX RECEPTACLE (GFCI/WP AS NOTED)"),
        ("light", "CEILING LUMINAIRE (F = FAN/LIGHT)"),
        ("switch", "SWITCH  ($S3$ = 3-WAY)"),
        ("sd", "SMOKE ALARM (CO = COMBO) - R314/R315"),
        ("note", "ALL 120V 15/20A BR. CIRCUITS AFCI - NEC 210.12"),
        ("note", "BATH/KIT/GAR/EXT/LNDRY GFCI - NEC 210.8"),
        ("note", "RECEPT. SPACING PER NEC 210.52 (12' MAX.)"),
        ("note", "SMOKE ALARMS INTERCONNECTED W/ BATT. BKUP"),
    ]
    for i, (k, v) in enumerate(items):
        y = 5.15 - i * 0.5
        if k == "recep":
            axp.add_patch(Circle((25.2, y + 0.07), 0.11, fill=False, ec=LN,
                                 lw=0.9, zorder=7))
            axp.plot([25.0, 25.4], [y + 0.07, y + 0.07], color=LN, lw=0.9)
        elif k == "light":
            axp.add_patch(Circle((25.2, y + 0.07), 0.13, fill=False, ec=LN,
                                 lw=0.9, zorder=7))
        elif k == "switch":
            txt(axp, 25.2, y, "$S$", size=8, ha="center", family="serif")
        elif k == "sd":
            axp.add_patch(Circle((25.2, y + 0.07), 0.13, fill=False, ec=LN,
                                 lw=0.9))
            txt(axp, 25.2, y + 0.02, "S", size=4.5, ha="center")
        txt(axp, 25.75, y, v, size=4.9, color=DM)
    txt(axp, 1.6, 22.9, "ELECTRICAL PLAN", size=12, weight="bold")
    txt(axp, 1.6, 22.45,
        "DEVICE LAYOUT DIAGRAMMATIC - CIRCUITING BY ELECTRICAL CONTRACTOR "
        "PER NEC", size=5.5, color=DM)
    north_arrow(axp, 30.6, 21.6)
    scale_bar(axp, 26.0, 20.6, 0.25)
    pdf.savefig(fig)
    plt.close(fig)

# --------------------------------------------------------- table helper -----
def mk_table(axp, x, y, title, cols, widths, rows, rh=0.46, tsize=9,
             hsize=5.4, csize=5.0):
    w = sum(widths)
    txt(axp, x, y + 0.25, title, size=tsize, weight="bold")
    h = rh * (len(rows) + 1)
    rect(axp, x, y - h, w, h, lw=1.2)
    rect(axp, x, y - rh, w, rh, lw=0.8, fill=True, fc=LN)
    cx = x
    for c, cw in zip(cols, widths):
        txt(axp, cx + 0.08, y - rh + 0.15, c, size=hsize, color=BG,
            weight="bold")
        cx += cw
    for i in range(1, len(rows) + 1):
        axp.plot([x, x + w], [y - rh * (i + 1), y - rh * (i + 1)], color=DM,
                 lw=0.5)
    cx = x
    for cw in widths[:-1]:
        cx += cw
        axp.plot([cx, cx], [y - h, y], color=DM, lw=0.5)
    for i, r in enumerate(rows):
        cx = x
        for v, cw in zip(r, widths):
            txt(axp, cx + 0.08, y - rh * (i + 2) + 0.15, v, size=csize)
            cx += cw
    return y - h

# ------------------------------------------------- G-002 code compliance ----
def sheet_code(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "G-002")
    y2 = mk_table(
        axp, 1.4, 21.8,
        "ROOM LIGHT, VENTILATION & EGRESS ANALYSIS - IRC R303 / R310",
        ["ROOM", "AREA (SF)", "REQ. GLAZING\n8% (SF)", "PROVIDED (SF)",
         "REQ. OPENABLE\n4% (SF)", "PROVIDED (SF)", "EGRESS REQ'D / PROVIDED"],
        [2.7, 1.3, 1.6, 1.8, 1.6, 1.6, 4.6],
        [
            ["BEDROOM 2", "143", "11.4", "20.0  (1 TYPE B)", "5.7", "10.0",
             "REQ'D / 8.2 SF NET CLR., SILL 30\" AFF"],
            ["BEDROOM 3", "143", "11.4", "40.0  (2 TYPE B)", "5.7", "20.0",
             "REQ'D / 8.2 SF NET CLR., SILL 30\" AFF"],
            ["PRIMARY BEDROOM", "154", "12.3", "40.0  (2 TYPE B)", "6.2",
             "20.0", "REQ'D / 8.2 SF NET CLR., SILL 30\" AFF"],
            ["OFFICE", "80", "6.4", "12.0  (1 TYPE A)", "3.2", "6.0", "N/A"],
            ["GREAT ROOM + DINING", "344", "27.5", "40.0  (SGD)", "13.8",
             "20.0", "N/A"],
            ["KITCHEN", "140", "11.2", "12.0  (1 TYPE A) + ADJ.", "5.6",
             "6.0", "N/A"],
            ["BATHS / LAUNDRY", "-", "-", "-", "-", "MECH.",
             "EXHAUST FANS PER R303.3 EXC. & M1505"],
        ], rh=0.52)
    txt(axp, 1.4, y2 - 0.35,
        "TYPE B = 4'-0\" x 5'-0\" S.H.  NET CLEAR OPENING 44.5\"W x 26.6\"H "
        "= 8.22 SF  >  5.7 SF REQ'D;  CLR. HT. 26.6\" > 24\" MIN.;  CLR. W. "
        "44.5\" > 20\" MIN.;  SILL 30\" < 44\" MAX.  -  COMPLIES R310.2.1",
        size=5.4, color=DM)
    y3 = mk_table(
        axp, 1.4, y2 - 1.4,
        "ENERGY COMPLIANCE - 2021 IECC, CLIMATE ZONE 4A (PRESCRIPTIVE "
        "R402.1.3)",
        ["COMPONENT", "REQUIRED", "PROVIDED", "STATUS"],
        [3.6, 4.8, 5.2, 1.6],
        [
            ["CEILING", "R-60", "R-60 BLOWN FIBERGLASS, ENERGY HEEL TRUSS",
             "OK"],
            ["WOOD FRAME WALL", "R-30 OR R-20+5CI OR R-13+10CI",
             "R-20 BATT + R-5 CONT. RIGID (CI)", "OK"],
            ["SLAB-ON-GRADE EDGE", "R-10 TO 2 FT", "R-10 XPS TO 2'-0\"", "OK"],
            ["FENESTRATION U-FACTOR", "0.30 MAX.", "0.30 (ALL UNITS)", "OK"],
            ["FENESTRATION SHGC", "0.40 MAX.", "0.40", "OK"],
            ["AIR LEAKAGE - R402.4", "3 ACH50 MAX., TESTED",
             "CONT. AIR BARRIER + BLOWER DOOR TEST", "OK"],
            ["DUCTS - R403.3", "R-8 ATTIC / LEAKAGE 4 CFM25 PER 100 SF",
             "R-8, SEALED, TESTED AT ROUGH-IN", "OK"],
            ["LIGHTING - R404", "100% HIGH-EFFICACY", "LED THROUGHOUT", "OK"],
        ], rh=0.5)
    y4 = mk_table(
        axp, 1.4, y3 - 1.4,
        "STRUCTURAL DESIGN LOADS & DEFLECTION - IRC R301",
        ["ITEM", "VALUE", "REFERENCE"],
        [4.6, 5.4, 5.2],
        [
            ["ROOF GROUND SNOW / LIVE LOAD", "25 PSF / 20 PSF",
             "R301.2.4 / TABLE R301.6"],
            ["ROOF / CEILING DEAD LOAD", "15 PSF / 10 PSF", "DESIGN"],
            ["FLOOR LIVE LOAD (SLEEPING)", "40 PSF (30 PSF)", "TABLE R301.5"],
            ["ULTIMATE WIND SPEED / EXPOSURE", "115 MPH / B", "R301.2.1"],
            ["SEISMIC DESIGN CATEGORY", "B", "R301.2.2"],
            ["DEFLECTION: RAFTERS/TRUSSES W/ CLG.", "L/240",
             "TABLE R301.7"],
            ["DEFLECTION: EXT. WALLS, BRITTLE FIN.", "H/240", "TABLE R301.7"],
        ], rh=0.48)
    mk_table(
        axp, 16.6, y3 - 1.4,
        "FASTENING SCHEDULE (EXCERPT) - IRC TABLE R602.3(1)",
        ["CONNECTION", "FASTENING"],
        [6.6, 7.2],
        [
            ["TOP OR SOLE PLATE TO STUD (END NAIL)", "(2) 16d COMMON"],
            ["STUD TO SOLE PLATE (TOE NAIL)", "(4) 8d OR (3) 16d"],
            ["DOUBLE TOP PLATE LAP SPLICE", "(8) 16d EA. SIDE OF JOINT"],
            ["TRUSS/RAFTER TO TOP PLATE", "(3) 8d TOE + H2.5A CLIP EA. END"],
            ["WALL SHEATHING 7/16\" OSB", "8d @ 6\" EDGES / 12\" FIELD"],
            ["ROOF SHEATHING 7/16\" OSB", "8d @ 6\" EDGES / 6\" GABLE END "
             "ZONE"],
            ["GYPSUM BOARD 1/2\"", "SCREWS @ 12\" FIELD / 8\" CLG."],
        ], rh=0.48)
    txt(axp, 1.4, 1.55,
        "ALL VALUES SHOWN ARE PRESCRIPTIVE-PATH MINIMUMS FROM THE 2021 "
        "IRC/IECC AS DRAWN. LOCAL AMENDMENTS GOVERN - CONFIRM WITH AHJ.",
        size=5.6, color=DM)
    pdf.savefig(fig)
    plt.close(fig)

# ------------------------------------------- S-201 roof framing / bracing ---
def sheet_roof_framing(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "S-201")
    ipf = 0.25
    ax = scaled_axes(fig, 1.2, 1.2, 30.4, 21.6, ipf, 30.0, 14.6)
    draw_plan_body(ax, faint=True, rooms=False)
    # trusses @ 24" o.c., spanning front-to-rear
    for i in range(1, 30):
        x = i * 2.0
        ax.plot([x, x], [-OH, D + OH], color=FD, lw=0.55, zorder=3)
    for x, lab in ((0.6, "GE-1"), (59.4, "GE-1")):
        ax.plot([x, x], [-OH, D + OH], color=DM, lw=1.0, zorder=4)
        txt(ax, x, D + 2.4, lab, size=5, ha="center", color=LN)
    leader(ax, 26, 25, 20.5, 34.8,
           'T-1 COMMON TRUSS @ 24" O.C. (TYP.)\nDESIGN BY TRUSS MFR. PER '
           'R802.10.2,\nSEALED DWGS. TO AHJ. H2.5A EA. BRG.', ha="right")
    # ridge + overhang outline
    ax.plot([-OH, W + OH], [16, 16], color=LN, lw=1.0, ls=(0, (8, 4)),
            zorder=5)
    txt(ax, 30, 17.0, "RIDGE", size=5.5, ha="center", color=LN)
    rect(ax, -OH, -OH, W + 2 * OH, D + 2 * OH, lw=0.8, color=DM,
         ls=(0, (3, 2)))
    # braced wall lines / panels (CS-WSP)
    bp_h = [((0.7, 2.65), 0), ((19.35, 23.3), 0), ((26.7, 31.3), 0),
            ((35.2, 41.8), 0), ((46.2, 52.3), 0), ((56.7, 59.3), 0),
            ((0.7, 2.8), 32), ((6.0, 13.3), 32), ((17.2, 24.8), 32),
            ((31.2, 39.8), 32), ((43.2, 50.8), 32), ((55.2, 59.3), 32)]
    bp_v = [((0.7, 16.9), 0), ((21.0, 25.8), 0), ((29.7, 31.6), 0),
            ((0.7, 4.0), 60), ((8.2, 15.3), 60), ((19.7, 24.3), 60),
            ((28.7, 31.3), 60)]
    for (a, b), yw in bp_h:
        yy = yw + (-1.0 if yw == 0 else 1.0)
        ax.plot([a, b], [yy, yy], color=LN, lw=3.0, zorder=6,
                solid_capstyle="butt")
    for (a, b), xw in bp_v:
        xx = xw + (-1.0 if xw == 0 else 1.0)
        ax.plot([xx, xx], [a, b], color=LN, lw=3.0, zorder=6,
                solid_capstyle="butt")
    txt(ax, 30, -3.0,
        "HEAVY LINES = BRACED WALL PANELS, METHOD CS-WSP (CONTINUOUSLY "
        "SHEATHED) PER R602.10.4 - MIN. 24\" PANELS AT CORNERS",
        size=5.5, ha="center", color=LN)
    # portal frames at garage door
    for x in (2.75, 19.25):
        rect(ax, x - 1.05, -0.2, 2.1, 1.0, lw=1.2)
        txt(ax, x, 1.6, "PF", size=5.5, ha="center", weight="bold")
    leader(ax, 19.25, 0.9, 24.5, -5.4,
           "PORTAL FRAME W/ HOLDOWNS EA. SIDE\nOF O.H. DOOR PER R602.10.6.2 "
           "- SEE 4/S-501", ha="left")
    # header marks
    for x, y, m in [(11, -1.9, "H-3"), (25, -1.9, "H-1"), (33, -1.9, "H-1"),
                    (44, -1.9, "H-1"), (54.5, -1.9, "H-1"), (28, 33.9, "H-2"),
                    (15, 33.9, "H-1"), (53, 33.9, "H-1"), (4.25, 33.9, "H-1"),
                    (41, 33.9, "H-1")]:
        tag(ax, x, y, m, "c", r=1.0, size=4.6)
    # header schedule
    y2 = mk_table(
        axp, 24.4, 8.3, "HEADER SCHEDULE",
        ["MARK", "OPENING", "HEADER", "TRIMMERS"],
        [0.75, 1.75, 2.6, 2.0],
        [
            ["H-1", "<= 4'-0\"", "(2) 2x10 SPF #2\nW/ 1/2\" PLY", "1J + 1K EA."],
            ["H-2", "6'-0\" SGD", "(2) 2x10 SPF #2", "2J + 1K EA."],
            ["H-3", "16' O.H. DOOR", "(2) 1-3/4x14 LVL\n2.0E", "2J + 2K + PF"],
            ["H-4", "INT. <= 6'-0\"", "(2) 2x10 SPF #2", "1J EA."],
        ], rh=0.62, tsize=8, hsize=5.2, csize=4.8)
    txt(axp, 24.4, y2 - 0.35, "VERIFY PER IRC TABLES R602.7(1)-(3);\n"
        "LVL PER MFR. LITERATURE, 1.9E MIN.", size=4.8, color=DM)
    txt(axp, 1.6, 22.9, "ROOF FRAMING & BRACED WALL PLAN", size=12,
        weight="bold")
    txt(axp, 1.6, 22.45,
        "TRUSSES 5:12 SPANNING 32'-0\", ENERGY HEEL; GABLE ENDS BRACED PER "
        "R602.10.8.2", size=5.5, color=DM)
    north_arrow(axp, 30.6, 21.6)
    scale_bar(axp, 26.0, 20.6, 0.25)
    pdf.savefig(fig)
    plt.close(fig)

# ------------------------------------------------- S-501 structural details -
def detail_title(axp, x, y, num, name, scale):
    tag_r = 0.28
    axp.add_patch(Circle((x + tag_r, y), tag_r, fill=False, ec=LN, lw=1.1,
                         zorder=6))
    txt(axp, x + tag_r, y + 0.05, num, size=7, ha="center", va="center",
        weight="bold")
    axp.plot([x + 2 * tag_r + 0.1, x + 9.0], [y + tag_r, y + tag_r], lw=0)
    txt(axp, x + 2 * tag_r + 0.15, y + 0.03, name, size=7.5, weight="bold",
        va="center")
    txt(axp, x + 2 * tag_r + 0.15, y - 0.33, scale, size=5, color=DM)

def sheet_struct_details(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "S-501")
    # --- 1: perimeter footing (3/4" = 1')
    ax = scaled_axes(fig, 1.4, 13.4, 9.2, 8.6, 0.75, 0.6, 1.0)
    rect(ax, -0.667, -2.667, 1.333, 0.667, lw=1.2)
    for bx in (-0.35, 0.35):
        ax.add_patch(Circle((bx, -2.45), 0.06, fc=LN, ec=LN, zorder=6))
    rect(ax, -0.25, -2.0, 0.5, 2.0, lw=1.2)
    rect(ax, 0.25, -0.333, 3.2, 0.333, lw=1.1)
    ax.plot([0.25, 3.45], [-0.583, -0.583], color=DM, lw=0.6, ls=(0, (2, 2)))
    rect(ax, -0.25, 0, 0.5, 2.6, lw=1.1)
    ax.plot([0.31, 0.31], [-0.333, -2.0], color=DM, lw=0.8)
    grade_hatch(ax, -2.6, -0.4, y=-0.4, step=0.7)
    dimh(ax, -0.667, 0.667, -2.667, -3.5, label='1\'-4"')
    dimv(ax, -2.667, -2.0, -0.667, -1.6, label='8"')
    leader(ax, 0, 1.8, 1.8, 3.2, 'P.T. SILL + 1/2" A.B. @ 6\'-0" O.C.,\n'
           '7" EMBED, 3x3x1/4 PL. WASHER', size=5)
    leader(ax, 1.8, -0.15, 2.9, 1.2, '4" SLAB W/ W.W.R. ON\nV.R. ON GRAN. '
           'BASE', size=5)
    leader(ax, 0.31, -1.2, 1.9, -1.6, 'R-10 RIGID TO 2\'-0"', size=5)
    leader(ax, -0.35, -2.4, -1.6, -3.3, '(2) #4 CONT.,\n3" CLR.', size=5,
           ha="right")
    detail_title(axp, 1.6, 12.9, "1", "TYPICAL PERIMETER FOOTING",
                 'SCALE: 3/4" = 1\'-0"')
    # --- 2: garage curb (3/4" = 1')
    ax = scaled_axes(fig, 11.8, 13.4, 9.2, 8.6, 0.75, 0.6, 1.0)
    rect(ax, -0.667, -2.667, 1.333, 0.667, lw=1.2)
    rect(ax, -0.25, -2.0, 0.5, 2.0, lw=1.2)
    rect(ax, -0.25, 0, 0.5, 0.5, lw=1.1)                      # curb
    rect(ax, 0.25, 0.5 - 0.333, 3.2, 0.333, lw=1.1)           # house slab
    rect(ax, -3.4, -0.333 - 0.125, 3.15, 0.333, lw=1.1)       # garage slab
    ax.plot([-3.4, -0.25], [-0.46 - 0.02, -0.125 - 0.02], lw=0)
    rect(ax, -0.25, 0.5, 0.5, 3.0, lw=1.1)                    # wall above
    ax.plot([-0.32, -0.32], [0.5, 3.5], color=DM, lw=0.7)
    txt(ax, -1.9, 0.85, 'GARAGE SIDE - 1/2" GYP. BD.\nFULL HT. - R302.6',
        size=5, ha="center")
    leader(ax, 0, 0.45, 1.9, 1.9, '6" CURB - TOP OF CURB 4"\nMIN. ABOVE '
           'GARAGE SLAB', size=5)
    leader(ax, -2.2, -0.28, -2.2, -1.7, 'GARAGE SLAB SLOPES 1/8"/FT\nTO '
           'DOOR - R309.1', size=5)
    dimv(ax, -0.125, 0.5, -3.4, -3.9, label='TYP.')
    detail_title(axp, 12.0, 12.9, "2", "CURB AT HOUSE / GARAGE WALL",
                 'SCALE: 3/4" = 1\'-0"')
    # --- 3: thickened slab (3/4" = 1')
    ax = scaled_axes(fig, 22.2, 13.4, 9.2, 8.6, 0.75, 0.0, 0.4)
    ax.plot([-3.2, -0.833], [-0.333, -0.333], color=LN, lw=1.1)
    ax.plot([0.833, 3.2], [-0.333, -0.333], color=LN, lw=1.1)
    ax.add_patch(Polygon([(-0.833, -0.333), (-0.583, -1.667),
                          (0.583, -1.667), (0.833, -0.333)], closed=True,
                         fill=False, ec=LN, lw=1.2, zorder=5))
    ax.plot([-3.2, 3.2], [0, 0], color=LN, lw=1.3)
    for bx in (-0.3, 0.3):
        ax.add_patch(Circle((bx, -1.45), 0.06, fc=LN, ec=LN, zorder=6))
    rect(ax, -0.16, 0, 0.32, 2.8, lw=1.0)
    txt(ax, 0, 3.3, 'INT. BEARING WALL', size=5.5, ha="center")
    dimh(ax, -0.833, 0.833, -1.667, -2.6, label='20"')
    dimv(ax, -1.667, 0, 0.9, 2.4, label='12"')
    leader(ax, 0.3, -1.4, 1.9, -1.9, '(2) #4 CONT.', size=5)
    detail_title(axp, 22.4, 12.9, "3", "THICKENED SLAB AT BEARING WALL",
                 'SCALE: 3/4" = 1\'-0"')
    # --- 4: garage portal frame (1/4" = 1')
    ax = scaled_axes(fig, 1.4, 1.8, 9.2, 9.4, 0.22, 11.0, 5.2)
    rect(ax, 1.5, 0, 19.0, 9.0, lw=1.2)                       # wall elevation
    rect(ax, 3.0, 0, 16.0, 7.0, lw=1.0, color=DM)             # door opening
    rect(ax, 1.5, 7.0, 19.0, 1.167, lw=1.2)                   # header band
    txt(ax, 11, 7.6, '(2) 1-3/4" x 14" LVL HEADER (H-3)', size=5.2,
        ha="center")
    for x0 in (1.5, 19.0 + 1.5 - 1.5):
        pass
    for x0 in (1.5, 19.0):
        rect(ax, x0 - 0.0 if x0 == 1.5 else x0 - 1.5 + 0.0,
             0, 1.5, 7.0, lw=1.0)
    for x0 in (1.6, 18.0):
        for yy in range(0, 7):
            ax.plot([x0, x0 + 1.3], [yy + 0.5, yy + 1.0], color=FD, lw=0.5)
    ax.plot([1.5, 20.5], [9.0, 9.0], color=LN, lw=1.2)
    for hx in (2.25, 19.75):
        ax.add_patch(Polygon([(hx - 0.55, 0.15), (hx + 0.55, 0.15),
                              (hx, 1.35)], closed=True, fill=False, ec=LN,
                             lw=1.1, zorder=6))
    leader(ax, 2.25, 1.2, 6.0, 3.4, 'HOLDOWN (HDU5 OR EQ.)\nON 5/8" A.B. '
           'EA. PANEL', size=5)
    leader(ax, 2.2, 5.5, 6.2, 5.6, '7/16" OSB W/ 8d @ 3" GRID\nWRAPPED TO '
           'HEADER + 1000 LB\nSTRAP OPP. SIDE - R602.10.6.2', size=5)
    dimh(ax, 1.5, 3.0, 0, -1.2, label='PNL')
    detail_title(axp, 1.6, 1.3, "4", "GARAGE PORTAL FRAME - R602.10.6.2",
                 'SCALE: 1/4" = 1\'-0"')
    # --- 5: holdown (1" = 1')
    ax = scaled_axes(fig, 11.8, 1.8, 9.2, 9.4, 1.0, 0.4, 1.4)
    rect(ax, -0.667, -2.0, 1.333, 0.667, lw=1.2)
    rect(ax, -0.25, -1.333, 0.5, 1.333, lw=1.2)
    ax.plot([-1.8, 1.8], [0, 0], color=LN, lw=1.2)
    rect(ax, -0.25, 0, 0.5, 0.125, lw=0.9)                    # sill
    rect(ax, -0.25, 0.125, 0.5, 3.0, lw=1.0)                  # stud pack
    txt(ax, 0, 3.4, "(2) STUD PACK", size=5, ha="center")
    rect(ax, 0.25, 0.25, 0.3, 1.4, lw=1.0)                    # holdown body
    ax.plot([0.4, 0.4], [-1.6, 0.25], color=LN, lw=1.2)       # anchor rod
    ax.plot([0.25, 0.55], [-1.6, -1.6], color=LN, lw=1.0)
    leader(ax, 0.55, 1.0, 1.7, 2.2, 'HDU HOLDOWN W/ SDS\nSCREWS TO STUDS',
           size=5)
    leader(ax, 0.42, -1.0, 1.7, -0.9, '5/8" A.B. W/ 12" EMBED\nOR SSTB '
           'ANCHOR', size=5)
    detail_title(axp, 12.0, 1.3, "5", "HOLDOWN AT PORTAL / SHEAR PANEL",
                 'SCALE: 1" = 1\'-0"')
    # --- 6: eave / energy heel (1" = 1')
    ax = scaled_axes(fig, 22.2, 1.8, 9.2, 9.4, 1.0, 0.2, 1.6)
    rect(ax, -0.25, -2.2, 0.5, 2.2, lw=1.1)                   # wall top
    ax.plot([-0.32, -0.32], [-2.2, 0], color=DM, lw=0.7)
    ax.plot([-0.25, 0.25], [-0.1, -0.1], color=DM, lw=0.6)    # dbl plate
    ax.plot([-0.25, 0.25], [0, 0], color=LN, lw=1.0)
    # heel + top chord
    ax.plot([-1.5, 3.4], [0.4 + (-1.5) * 0, 0.4], lw=0)
    ax.plot([-1.5, 3.4], [1.25 - 1.5 * 5 / 12 + 0.625, 1.25 + 3.4 * 5 / 12],
            color=LN, lw=1.2)
    ax.plot([0.25, 3.4], [1.25, 1.25], lw=0)
    ax.plot([-0.25, 3.4], [1.05, 1.05], color=LN, lw=0.9)     # ceiling plane
    ax.plot([0.0, 0.0], [0, 1.05], color=FD, lw=0.7)
    # baffle + insulation
    xx = 0.3
    while xx < 3.2:
        ax.add_patch(Arc((xx, 1.28), 0.42, 0.5, theta1=0, theta2=180, ec=DM,
                         lw=0.5, zorder=3))
        xx += 0.42
    ax.plot([-0.1, 0.9], [1.15, 1.75], color=LN, lw=0.9)      # baffle
    # fascia + gutter + soffit
    ax.plot([-1.5, -1.5], [0.4, 1.0], color=LN, lw=1.1)
    rect(ax, -1.95, 0.45, 0.42, 0.5, lw=0.9)
    ax.plot([-1.5, -0.25], [0.4, 0.4], color=LN, lw=0.9)
    for sx in (-1.25, -0.85):
        ax.plot([sx, sx + 0.25], [0.4, 0.4], color=DM, lw=2.0)
    leader(ax, -0.9, 0.42, -1.6, -0.9, 'VENTED SOFFIT -\nNFA PER R806',
           size=5, ha="right")
    leader(ax, 0.5, 1.5, 1.9, 2.6, 'BAFFLE - 1" MIN. AIR SPACE', size=5)
    leader(ax, 1.6, 1.28, 2.3, 0.55, 'R-60 FULL DEPTH AT PLATE\n(ENERGY '
           'HEEL 12" MIN.)', size=5)
    leader(ax, -1.74, 0.7, -2.6, 1.9, 'GUTTER ON\nDRIP EDGE', size=5,
           ha="right")
    detail_title(axp, 22.4, 1.3, "6", "EAVE / ENERGY HEEL",
                 'SCALE: 1" = 1\'-0"')
    pdf.savefig(fig)
    plt.close(fig)

# ------------------------------------------------------- A-102 roof plan ----
def sheet_roof_plan(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "A-102")
    ipf = 0.125
    ax = scaled_axes(fig, 1.2, 1.2, 30.4, 21.6, ipf, 30.0, 14.0)
    # eave outline + wall line below
    rect(ax, -OH, -OH, W + 2 * OH, D + 2 * OH, lw=1.6)
    rect(ax, 0, 0, W, D, lw=0.7, color=DM, ls=(0, (4, 3)))
    ax.plot([-OH, W + OH], [16, 16], color=LN, lw=1.4)
    # ridge vent
    ax.plot([10, 50], [16, 16], color=LN, lw=3.0, solid_capstyle="butt")
    txt(ax, 30, 17.2, 'CONT. RIDGE VENT - 40 LF @ 18 SQ.IN./LF NFA',
        size=5.5, ha="center")
    # slope arrows
    for ydir, y0 in ((1, 16), (-1, 16)):
        for xa in (15, 45):
            ax.annotate("", xy=(xa, y0 + ydir * 12), xytext=(xa, y0 + ydir * 4),
                        arrowprops=dict(arrowstyle="->", color=DM, lw=1.0))
            txt(ax, xa + 1.2, y0 + ydir * 8, "5:12", size=6, color=LN)
    # porch gable
    rect(ax, 20.5, -7.5, 9.0, 6.0 + OH, lw=1.2)
    ax.plot([25, 25], [-7.5, 0], color=LN, lw=1.0)
    ax.plot([20.5, 25], [-1.5, 0], color=DM, lw=0.8, ls=(0, (4, 3)))
    ax.plot([29.5, 25], [-1.5, 0], color=DM, lw=0.8, ls=(0, (4, 3)))
    txt(ax, 25, -9.0, "PORCH GABLE 4:12 - VALLEY FLASHING EA. SIDE",
        size=5, ha="center", color=DM)
    # gutters + downspouts
    for yy in (-OH, D + OH):
        ax.plot([-OH, W + OH], [yy, yy], color=LN, lw=2.2)
    for cx, cy in ((-OH, -OH), (W + OH, -OH), (-OH, D + OH), (W + OH, D + OH)):
        rect(ax, cx - 0.9 if cx > 0 else cx, cy - 0.9 if cy > 0 else cy,
             0.9, 0.9, lw=1.0)
    txt(ax, -4.2, D / 2, "D.S. AT 4 CORNERS,\nSPLASH BLOCKS", size=5,
        ha="center", rot=90, color=DM)
    txt(ax, 30, D + 3.4, 'K-STYLE GUTTER, TYP. AT EAVES', size=5.5,
        ha="center", color=DM)
    # dims
    dimh(ax, -OH, W + OH, -OH, -12.0)
    dimv(ax, -OH, D + OH, -OH, -14.0)
    dimh(ax, -OH, 0, -OH, -10.6, label='1\'-6"')
    dimv(ax, 16, D + OH, W + OH, 66.5, label="17'-6\"")
    dimv(ax, -OH, 16, W + OH, 66.5, label="17'-6\"")
    # notes + vent calc
    rect(axp, 24.4, 2.2, 7.0, 6.2, lw=1.1)
    txt(axp, 24.7, 7.95, "ROOF NOTES", size=8, weight="bold")
    rn = [
        "1. CLASS A ARCH. COMP. SHINGLES PER R905.2,",
        "   FASTENED PER MFR. HIGH-WIND SPEC.",
        "2. SYNTHETIC UNDERLAYMENT PER R905.1.1.",
        "3. ICE BARRIER AT EAVES TO 24\" INSIDE",
        "   EXT. WALL LINE WHERE REQ'D - R905.1.2.",
        "4. DRIP EDGE AT EAVES & RAKES - R905.2.8.5.",
        "5. ATTIC VENT CALC (R806.2, 1/300 BALANCED):",
        "   AREA 1,920 SF / 300 = 6.40 SF NFA REQ'D.",
        "   PROV: RIDGE 40LF x 18 = 5.00 SF (UPPER)",
        "   SOFFIT CONT. VENT = 5.60 SF (LOWER). OK.",
        "6. NO PLUMBING VENTS WITHIN 10' OF, OR 3'",
        "   ABOVE, ANY OPERABLE OPENING - P3103.5.",
    ]
    for i, n in enumerate(rn):
        txt(axp, 24.7, 7.5 - i * 0.42, n, size=4.9, color=DM)
    txt(axp, 1.6, 22.9, "ROOF PLAN", size=12, weight="bold")
    txt(axp, 1.6, 22.45, 'GABLE ROOF 5:12, 18" OVERHANGS, ENERGY-HEEL '
        'TRUSSES @ 24" O.C.', size=5.5, color=DM)
    north_arrow(axp, 30.6, 21.6)
    scale_bar(axp, 25.4, 20.6, 0.125, (0, 8, 16, 32), 'SCALE: 1/8" = 1\'-0"')
    pdf.savefig(fig)
    plt.close(fig)

# ------------------------------------------- MP-101 plumbing & mechanical ---
def sheet_mp(pdf):
    fig = plt.figure(figsize=(SHEET_W, SHEET_H))
    axp = sheet_frame(fig, "MP-101")
    ipf = 0.25
    ax = scaled_axes(fig, 1.2, 1.2, 30.4, 21.6, ipf, 30.0, 14.6)
    draw_plan_body(ax, faint=True, rooms=False)
    draw_openings(ax, with_tags=False)
    draw_fixtures(ax)
    c = LN
    # ---- DWV mains (dashed heavy)
    dwv = dict(color=c, lw=1.3, ls=(0, (6, 3)), zorder=6)
    ax.plot([42, 42, 40, 40], [28, 16, 15, -4], **dwv)          # main run
    ax.plot([55.5, 55.5, 42], [17, 15.8, 15.8], **dwv)          # bath 2 branch
    ax.plot([15, 15, 21.5], [30, 21.3, 21.3], **dwv)            # kitchen
    ax.plot([21.5, 34, 40, 40], [21.3, 20.6, 16, 15], **dwv)
    ax.plot([2.5, 2.5, 8.5, 15], [30, 22.8, 21.6, 21.4], **dwv)  # laundry
    ax.plot([35.2, 38.5, 40], [22.6, 17.5, 16.5], **dwv)        # powder
    txt(ax, 41.2, 5, '3" SAN.', size=5, rot=90, color=c)
    txt(ax, 27, 22.2, '2" W.', size=5, color=c)
    # cleanout + exit
    ax.add_patch(Circle((40, -3), 0.6, fill=False, ec=c, lw=1.0, zorder=7))
    txt(ax, 40, -3, "CO", size=4.2, ha="center", va="center", z=8)
    leader(ax, 40, -4.2, 44, -6.8, '4" SAN. SEWER TO STREET @ 2% MIN.\n'
           'CO AT EXIT + PROP. LINE - P3005.2', ha="left")
    # vents
    for vx, vy in ((15.6, 30.5), (55.9, 18.2), (41.2, 27.2)):
        ax.add_patch(Circle((vx, vy), 0.55, fill=False, ec=c, lw=0.9,
                            zorder=7))
        txt(ax, vx, vy, "V", size=4.5, ha="center", va="center", z=8)
    txt(ax, 47.5, 29.8, '2" VTR (TYP. 3) - P3103', size=4.8, color=DM)
    # hose bibbs
    for hx, hy, r in ((0.3, 6.0, 90), (44.0, 31.7, 0)):
        txt(ax, hx + (1.3 if r == 90 else 0), hy + (0 if r == 90 else -1.3),
            "H.B.", size=4.5, ha="center", color=c)
        ax.add_patch(Circle((hx, hy), 0.4, fill=False, ec=c, lw=0.9, zorder=7))
    # WH relabel + condenser
    leader(ax, 20.2, 21.3, 6.5, 38.6, '50-GAL ELEC. W.H. ON 18" PLATFORM,\n'
           'PAN + T&P TO EXT. - M1307 / P2801', ha="left")
    rect(ax, -3.6, 24.0, 2.6, 3.2, lw=1.0)
    txt(ax, -2.3, 25.6, "A/C\nCOND.", size=4.5, ha="center", va="center",
        color=c)
    # ---- mechanical: supply registers, return, exhaust
    def reg(x, y):
        rect(ax, x - 0.6, y - 0.6, 1.2, 1.2, lw=0.8, color=c)
        ax.plot([x - 0.6, x + 0.6], [y - 0.6, y + 0.6], color=c, lw=0.5)
        ax.plot([x - 0.6, x + 0.6], [y + 0.6, y - 0.6], color=c, lw=0.5)
    for x, y in [(25, 2.5), (33, 2.5), (43.5, 2.2), (54.5, 2.2), (30, 11),
                 (28, 30.5), (15, 30.4), (4, 30.4), (53, 30.0), (42, 30.8),
                 (57, 14.5), (42, 19.5)]:
        reg(x, y)
    rect(ax, 28.5, 19.4, 3.0, 1.6, lw=0.9, color=c)
    txt(ax, 30, 20.2, "RA", size=4.5, ha="center", va="center", color=c)
    duct = dict(color=FD, lw=0.9, ls=(0, (3, 2)), zorder=5)
    ax.plot([17.9, 25, 25], [20.3, 20.3, 2.5], **duct)
    ax.plot([25, 33], [7, 2.5], **duct)
    ax.plot([17.9, 30, 43.5, 54.5], [20.3, 12, 4, 2.2], **duct)
    ax.plot([17.9, 15, 4], [21.3, 29, 30.4], **duct)
    ax.plot([17.9, 28, 42], [21.3, 29.5, 30.2], **duct)
    ax.plot([30, 42, 53], [12, 19.5, 29.4], **duct)
    txt(ax, 22, 16.5, "SUPPLY TRUNKS IN ATTIC,\nR-8 - IECC R403.3.1",
        size=4.6, ha="center", color=DM)
    # exhaust fans
    for fx, fy, lab in ((57, 19.5, "50"), (44, 26.5, "50"), (36, 25.8, "50"),
                        (4, 26.5, "50")):
        ax.add_patch(Circle((fx, fy), 0.6, fill=False, ec=c, lw=0.9, zorder=7))
        txt(ax, fx, fy, "F", size=4.5, ha="center", va="center", z=8)
        txt(ax, fx, fy - 1.15, f"{lab} CFM", size=3.8, ha="center", color=DM)
    leader(ax, 4, 31.4, 8, 34.8, "DRYER EXH. TO EXT., SMOOTH METAL,\n35' "
           "MAX. EQUIV. LEN. - M1502", ha="left")
    leader(ax, 18.7, 31.4, 24, 34.8, "RANGE HOOD 100+ CFM VENTED\nTO EXT. - "
           "M1503", ha="left")
    # ---- fixture / equipment schedule
    y2 = mk_table(
        axp, 24.2, 12.8, "PLUMBING FIXTURE SCHEDULE (DWV)",
        ["FIXTURE", "QTY", "TRAP", "DFU"],
        [3.3, 0.8, 1.1, 0.9],
        [
            ["WATER CLOSET 1.28 GPF", "3", "INT.", "3"],
            ["LAVATORY", "4", '1-1/4"', "1"],
            ["KITCHEN SINK + DW", "1", '1-1/2"', "2"],
            ["TUB / SHOWER", "1", '1-1/2"', "2"],
            ["SHOWER (PRIMARY)", "1", '2"', "2"],
            ["CLOTHES WASHER", "1", '2"', "2"],
            ["TOTAL (4\" BLDG. DRAIN OK)", "-", "-", "23"],
        ], rh=0.42, tsize=7.5, hsize=5.0, csize=4.6)
    mk_table(
        axp, 24.2, y2 - 0.9, "MECHANICAL VENTILATION - M1505",
        ["SPACE", "RATE"],
        [3.3, 2.8],
        [
            ["BATHS (INTERMITTENT)", "50 CFM"],
            ["KITCHEN HOOD (INTERM.)", "100 CFM"],
            ["DRYER", "PER MFR."],
            ["WHOLE-DWELLING (ASHRAE\n62.2 / M1505.4)", "60 CFM CONT."],
        ], rh=0.5, tsize=7.5, hsize=5.0, csize=4.6)
    txt(axp, 24.2, 4.6,
        "HVAC: ELEC. HEAT PUMP, FAU IN GARAGE W/ SEALED\n"
        "COMBUSTION N/A (ALL-ELECTRIC). MANUAL J/S/D CALCS\n"
        "BY MECH. CONTRACTOR TO AHJ PRIOR TO ROUGH-IN.\n"
        "WATER PIPING PEX PER P2906; PRV IF STREET > 80 PSI\n"
        "- P2903.3.1. WATER HAMMER ARRESTORS AT W/D & DW.",
        size=5.0, color=DM, va="top")
    txt(axp, 1.6, 22.9, "PLUMBING & MECHANICAL PLAN", size=12, weight="bold")
    txt(axp, 1.6, 22.45,
        "DWV SHOWN DASHED; SUPPLY DUCTS SCHEMATIC - COORDINATE W/ TRUSS "
        "LAYOUT", size=5.5, color=DM)
    north_arrow(axp, 30.6, 21.6)
    scale_bar(axp, 26.0, 20.6, 0.25)
    pdf.savefig(fig)
    plt.close(fig)

# ------------------------------------------------------------------- main ---
def main(out):
    with PdfPages(out) as pdf:
        sheet_cover(pdf)
        sheet_code(pdf)
        sheet_site(pdf)
        sheet_foundation(pdf)
        sheet_roof_framing(pdf)
        sheet_struct_details(pdf)
        sheet_floor(pdf)
        sheet_roof_plan(pdf)
        sheet_elev_front_rear(pdf)
        sheet_elev_sides(pdf)
        sheet_section(pdf)
        sheet_schedules(pdf)
        sheet_electrical(pdf)
        sheet_mp(pdf)
        d = pdf.infodict()
        d["Title"] = "Rue Residence - Blueprint Set (Sample)"
        d["Author"] = "Meridian & Vault Residential Design Studio (sample)"
        d["Subject"] = ("Single-family residence drawing set - "
                        "NOT FOR CONSTRUCTION")
        d["Keywords"] = "blueprint, floor plan, elevations, IRC 2021, sample"
    print("wrote", out)

if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else "blueprints.pdf")
