"""
Build enriched 2D pixel-art White Cat sprite sheet (from MIT oneko.gif base)
plus matching 2D pixel Cat House sprites in Vintage Dusty Rose palette.
Outputs:
  - static/img/cat/white_cat_sheet.png (256x160, 8x5 grid of 32x32 tiles)
  - static/img/cat/cat_house_open.png  (64x56 cozy open pixel cat house)
  - static/img/cat/cat_house_closed.png (64x56 cozy tucked-in pixel cat house w/ warm window glow)
"""
import os
from PIL import Image, ImageDraw

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE_DIR, "static", "img", "cat")
os.makedirs(OUT_DIR, exist_ok=True)

RAW_GIF = r"C:\Users\DD\.gemini\antigravity\brain\13d557aa-925c-49a4-871f-3b9234a60dab\scratch\oneko.gif"
PREVIEW_DIR = r"C:\Users\DD\.gemini\antigravity\brain\13d557aa-925c-49a4-871f-3b9234a60dab\scratch"

OUTLINE = (54, 40, 46, 255)      # warm plum-charcoal outline (#36282E)
WHITE = (255, 253, 253, 255)     # soft snow-cream fur
SHADE = (240, 229, 232, 255)     # subtle belly/tail blush shadow
PINK = (233, 158, 176, 255)      # soft pastel rose ears/nose/cheeks
HEART = (214, 92, 118, 255)      # vivid rose heart
ZZZ_COL = (163, 82, 98, 255)     # vintage dusty rose Zzz
STAR_GOLD = (232, 180, 74, 255)   # spinning dizzy star gold
STAR_ROSE = (214, 92, 118, 255)   # spinning dizzy star rose
CLEAR = (0, 0, 0, 0)


def recolor_oneko_tile(tile: Image.Image) -> Image.Image:
    """Recolor raw B/W oneko tile to warm plum outline + crisp cream-white fur + subtle underside shade."""
    im = tile.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 128:
                px[x, y] = CLEAR
            elif r < 90 and g < 90 and b < 90:
                px[x, y] = OUTLINE
            else:
                px[x, y] = WHITE
    # Subtle 1px shadow right inside bottom/side fur edges for richer depth
    out = im.copy()
    opx = out.load()
    for y in range(1, h - 1):
        for x in range(w):
            if px[x, y] == WHITE and px[x, y + 1] == OUTLINE:
                opx[x, y] = SHADE
    return out


def crop_tile(sheet: Image.Image, col: int, row: int) -> Image.Image:
    return sheet.crop((col * 32, row * 32, (col + 1) * 32, (row + 1) * 32))


def paste_tile(dst: Image.Image, tile: Image.Image, col: int, row: int):
    dst.paste(tile, (col * 32, row * 32))


def add_heart(im: Image.Image, ox: int, oy: int):
    d = ImageDraw.Draw(im)
    pts = [
        (1, 0), (2, 0), (4, 0), (5, 0),
        (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1),
        (0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2),
        (1, 3), (2, 3), (3, 3), (4, 3), (5, 3),
        (2, 4), (3, 4), (4, 4),
        (3, 5),
    ]
    for dx, dy in pts:
        if 0 <= ox + dx < 32 and 0 <= oy + dy < 32:
            d.point((ox + dx, oy + dy), fill=HEART)


def add_ear_pink_and_blush_front(im: Image.Image):
    """Add tiny pastel pink inner ears, nose & soft blush cheeks on front-facing sit tile (3,3)."""
    px = im.load()
    # Inner ear pink tints (verified from ASCII map of tile 3,3)
    for (x, y) in [(12, 7), (12, 8), (20, 7), (20, 8), (11, 7), (21, 7)]:
        if px[x, y] == WHITE or px[x, y] == SHADE:
            px[x, y] = PINK
    # Cute pink nose at (16, 14)
    px[16, 14] = PINK
    # Soft blush cheeks below eyes
    for (x, y) in [(12, 13), (20, 13), (11, 13), (21, 13)]:
        if px[x, y] == WHITE or px[x, y] == SHADE:
            px[x, y] = PINK


def build_front_base(raw_idle: Image.Image) -> Image.Image:
    im = raw_idle.copy()
    add_ear_pink_and_blush_front(im)
    return im


def build_blink_tile(front: Image.Image) -> Image.Image:
    im = front.copy()
    px = im.load()
    # Exact eye columns on oneko (3,3): x=13 & x=19, y=10..12
    for cx in (13, 19):
        for y in (10, 11, 12):
            px[cx, y] = WHITE
        for dx in (-1, 0, 1):
            px[cx + dx, 12] = OUTLINE
    return im


def build_happy_tile(front: Image.Image, heart_y: int = 1) -> Image.Image:
    im = front.copy()
    px = im.load()
    # Happy ^ ^ arcs at exact eye coords (x=13, 19; y=10..12)
    for cx in (13, 19):
        for y in (10, 11, 12):
            px[cx, y] = WHITE
        px[cx, 10] = OUTLINE
        px[cx - 1, 11] = OUTLINE
        px[cx + 1, 11] = OUTLINE
    # Brighter rosy cheeks
    for (x, y) in [(11, 13), (12, 13), (20, 13), (21, 13)]:
        px[x, y] = PINK
    add_heart(im, 24, heart_y)
    return im


def build_tail_wag_tile(front: Image.Image) -> Image.Image:
    """Copy front sit tile & flick tail tip slightly up-right."""
    im = front.copy()
    px = im.load()
    # Shift pixels in bottom-right tail region (x>=24, y>=20) up by 1-2px
    tail = []
    for y in range(21, 32):
        for x in range(23, 32):
            if px[x, y] != CLEAR:
                tail.append((x, y, px[x, y]))
                px[x, y] = CLEAR
    for x, y, c in tail:
        ny = max(18, y - 2)
        px[x, ny] = c
    return im


def build_loaf_tile() -> Image.Image:
    """Hand-crafted crisp 32x32 cozy tucked white cat loaf matching oneko outline/style."""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Soft loaf body silhouette (rounded oval flat on bottom y=28)
    d.rounded_rectangle([5, 16, 26, 28], radius=5, fill=WHITE, outline=OUTLINE, width=1)
    # Subtle tummy tuck shadow
    d.line([(7, 27), (24, 27)], fill=SHADE, width=1)
    # Tucked front paws line
    d.line([(10, 26), (13, 26)], fill=OUTLINE, width=1)
    d.line([(18, 26), (21, 26)], fill=OUTLINE, width=1)
    # Head on left side resting cozy
    d.rounded_rectangle([4, 12, 16, 22], radius=4, fill=WHITE, outline=OUTLINE, width=1)
    # Pointy ears
    d.polygon([(5, 14), (6, 8), (10, 12)], fill=WHITE, outline=OUTLINE)
    d.polygon([(11, 12), (14, 8), (16, 14)], fill=WHITE, outline=OUTLINE)
    # Clear inside seam where head meets body
    d.line([(7, 13), (14, 13)], fill=WHITE)
    d.line([(15, 17), (15, 21)], fill=WHITE)
    # Inner pink ears
    d.point((7, 11), fill=PINK)
    d.point((13, 11), fill=PINK)
    # Peaceful closed sleepy eyes
    d.line([(6, 17), (8, 17)], fill=OUTLINE)
    d.line([(11, 17), (13, 17)], fill=OUTLINE)
    # Cute pink nose + blush
    d.point((9, 19), fill=PINK)
    d.point((10, 19), fill=PINK)
    d.point((6, 19), fill=PINK)
    d.point((13, 19), fill=PINK)
    # Tiny curled tail wrapping right edge
    d.arc([22, 20, 29, 28], start=260, end=100, fill=OUTLINE)
    d.line([(24, 22), (26, 24)], fill=SHADE)
    return im


def build_stretch_tile() -> Image.Image:
    """Classic big cat bow stretch (facing right, front paws low, butt & tail high!)."""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Tail shooting straight up-left
    d.line([(5, 16), (3, 7)], fill=OUTLINE, width=3)
    d.line([(5, 16), (3, 7)], fill=WHITE, width=1)
    # Hind legs + raised hips
    d.rounded_rectangle([4, 15, 11, 28], radius=3, fill=WHITE, outline=OUTLINE)
    # Sloping back from high hips down to stretched chest
    d.polygon([(7, 15), (21, 23), (20, 27), (7, 22)], fill=WHITE, outline=OUTLINE)
    # Smooth white interior overlap
    d.rectangle([8, 17, 10, 21], fill=WHITE)
    # Stretched front paws flat along floor
    d.rounded_rectangle([18, 25, 29, 28], radius=1, fill=WHITE, outline=OUTLINE)
    # Low head tucked happily forward
    d.rounded_rectangle([18, 15, 28, 24], radius=4, fill=WHITE, outline=OUTLINE)
    # Pointy ears
    d.polygon([(20, 16), (21, 11), (24, 15)], fill=WHITE, outline=OUTLINE)
    d.polygon([(24, 15), (27, 11), (27, 16)], fill=WHITE, outline=OUTLINE)
    d.line([(21, 16), (26, 16)], fill=WHITE)
    d.point((22, 14), fill=PINK)
    d.point((26, 14), fill=PINK)
    # Satisfied closed eyes & pink nose
    d.line([(21, 20), (23, 20)], fill=OUTLINE)
    d.line([(25, 20), (26, 20)], fill=OUTLINE)
    d.point((27, 21), fill=PINK)
    # Subtle shade line
    d.line([(12, 22), (18, 25)], fill=SHADE)
    return im


def build_drag_tile(paw_shift: int = 0) -> Image.Image:
    """Cute dangling scruff-held white cat when user drags it through the air!"""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Dangling swaying tail at bottom
    tx = 16 + paw_shift
    d.line([(16, 24), (tx, 30)], fill=OUTLINE, width=3)
    d.line([(16, 24), (tx, 30)], fill=WHITE, width=1)
    # Elongated vertical body
    d.rounded_rectangle([10, 13, 21, 25], radius=4, fill=WHITE, outline=OUTLINE)
    # Dangling little legs
    d.rounded_rectangle([10 + paw_shift, 22, 13 + paw_shift, 28], radius=1, fill=WHITE, outline=OUTLINE)
    d.rounded_rectangle([18 + paw_shift, 22, 21 + paw_shift, 28], radius=1, fill=WHITE, outline=OUTLINE)
    # Front dangling paws near chest
    d.rounded_rectangle([8 - paw_shift, 15, 11 - paw_shift, 20], radius=1, fill=WHITE, outline=OUTLINE)
    d.rounded_rectangle([20 - paw_shift, 15, 23 - paw_shift, 20], radius=1, fill=WHITE, outline=OUTLINE)
    # Round surprised head
    d.rounded_rectangle([8, 4, 23, 15], radius=5, fill=WHITE, outline=OUTLINE)
    d.polygon([(9, 7), (9, 1), (13, 5)], fill=WHITE, outline=OUTLINE)
    d.polygon([(18, 5), (22, 1), (22, 7)], fill=WHITE, outline=OUTLINE)
    d.line([(10, 6), (21, 6)], fill=WHITE)
    d.line([(12, 14), (19, 14)], fill=WHITE)
    d.point((10, 4), fill=PINK)
    d.point((21, 4), fill=PINK)
    # Wide surprised O-eyes (symmetric!) + tiny 'o' mouth!
    d.rectangle([11, 8, 13, 10], fill=OUTLINE)
    d.rectangle([18, 8, 20, 10], fill=OUTLINE)
    d.point((11, 8), fill=WHITE)
    d.point((18, 8), fill=WHITE)
    d.point((15, 11), fill=PINK)
    d.point((16, 11), fill=PINK)
    d.rectangle([15, 12, 16, 13], fill=OUTLINE)
    return im


def build_cat_house(closed: bool = False) -> Image.Image:
    """Cozy 64x56 pixel-art Vintage Dusty Rose Cat House ("chuồng mèo")."""
    im = Image.new("RGBA", (64, 56), CLEAR)
    d = ImageDraw.Draw(im)

    ROOF = (163, 82, 98, 255)        # --primary Vintage Dusty Rose
    ROOF_DARK = (128, 58, 72, 255)
    ROOF_HI = (196, 122, 138, 255)
    WALL = (255, 248, 244, 255)      # warm cream plaster
    WALL_SH = (239, 224, 220, 255)
    TRIM = (199, 157, 130, 255)      # warm wood trim
    TRIM_DARK = (146, 106, 82, 255)
    DOOR_DARK = (68, 48, 54, 255)    # cozy dark interior
    CUSHION = (235, 191, 200, 255)
    GLOW = (252, 225, 156, 255)      # warm amber lamp glow when cat sleeps inside
    HEART_C = (224, 106, 132, 255)
    GRASS = (146, 189, 166, 255)

    # Soft mat base
    d.rounded_rectangle([4, 49, 59, 54], radius=2, fill=GRASS, outline=OUTLINE)
    # Walls
    d.rectangle([12, 24, 51, 50], fill=WALL, outline=OUTLINE)
    # Wall shading stripe on right side
    d.rectangle([47, 25, 50, 49], fill=WALL_SH)
    # Subtle wood plank lines
    for wy in (32, 39, 45):
        d.line([(13, wy), (50, wy)], fill=WALL_SH)

    # Pitched Vintage Rose Roof
    roof_pts = [(4, 26), (31, 6), (32, 6), (59, 26), (59, 28), (4, 28)]
    d.polygon(roof_pts, fill=ROOF, outline=OUTLINE)
    # Roof highlight shingle edge & underside shadow
    d.line([(7, 25), (31, 8)], fill=ROOF_HI, width=2)
    d.line([(33, 8), (56, 25)], fill=ROOF_DARK, width=2)
    d.line([(5, 27), (58, 27)], fill=ROOF_DARK)
    # Cute cat-ear silhouette accents on the roof ridge!
    d.polygon([(19, 14), (20, 6), (26, 10)], fill=ROOF, outline=OUTLINE)
    d.polygon([(37, 10), (43, 6), (44, 14)], fill=ROOF, outline=OUTLINE)
    d.point((21, 9), fill=CUSHION)
    d.point((42, 9), fill=CUSHION)

    # Chimney / little wooden plaque
    d.rounded_rectangle([24, 17, 39, 24], radius=2, fill=TRIM, outline=OUTLINE)
    # Mini pixel heart on plaque (centered & symmetric)
    for dx, dy in [(0,0),(1,0),(3,0),(4,0),(0,1),(1,1),(2,1),(3,1),(4,1),(1,2),(2,2),(3,2),(2,3)]:
        d.point((29 + dx, 19 + dy), fill=HEART_C)

    # Arch doorway
    if not closed:
        # Open inviting dark door with pink cushion inside
        d.rounded_rectangle([21, 29, 42, 50], radius=9, fill=DOOR_DARK, outline=TRIM_DARK, width=2)
        d.rectangle([22, 43, 41, 49], fill=CUSHION)
        d.line([(23, 44), (40, 44)], fill=(248, 224, 229, 255))
        # Open doorway top flat line removed at bottom
        d.line([(22, 50), (41, 50)], fill=OUTLINE)
    else:
        # Cozy tucked-in state: soft warm amber window glow & sleeping white cat peeking inside!
        d.rounded_rectangle([21, 29, 42, 50], radius=9, fill=(92, 62, 70, 255), outline=TRIM_DARK, width=2)
        d.rounded_rectangle([24, 33, 39, 44], radius=5, fill=GLOW)
        # Sleeping white cat silhouette peeking out cozily on cushion!
        d.rounded_rectangle([25, 38, 38, 46], radius=4, fill=WHITE, outline=OUTLINE)
        d.polygon([(26, 39), (27, 34), (30, 38)], fill=WHITE, outline=OUTLINE)
        d.polygon([(33, 38), (36, 34), (37, 39)], fill=WHITE, outline=OUTLINE)
        d.line([(28, 39), (35, 39)], fill=WHITE)
        d.line([(28, 42), (30, 42)], fill=OUTLINE)
        d.line([(33, 42), (35, 42)], fill=OUTLINE)
        d.point((31, 43), fill=PINK)
        d.point((32, 43), fill=PINK)
        # Soft pink blanket edge
        d.rectangle([22, 45, 41, 49], fill=CUSHION, outline=OUTLINE)

    # Mini side paw windows
    for wx in (14, 45):
        d.rectangle([wx, 33, wx + 4, 37], fill=GLOW if closed else (218, 232, 238, 255), outline=TRIM_DARK)

    return im


def add_star(im: Image.Image, cx: int, cy: int, color):
    """Tiny crisp 5px pixel star."""
    d = ImageDraw.Draw(im)
    for dx, dy in [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)]:
        if 0 <= cx + dx < 32 and 0 <= cy + dy < 32:
            d.point((cx + dx, cy + dy), fill=color)


def build_dizzy_tile(front: Image.Image, phase: int = 0) -> Image.Image:
    """Sitting white cat with dizzy X / > < eyes, wavy mouth, and orbiting stars!"""
    im = front.copy()
    px = im.load()
    # Clear vertical eyes at exact coords (x=13, 19; y=10..12) & mouth/nose area
    for cx in (13, 19):
        for y in (10, 11, 12):
            px[cx, y] = WHITE
    if phase in (0, 1):
        # Cute dizzy X-eyes + wavy mouth
        for cx in (13, 19):
            px[cx - 1, 10] = OUTLINE
            px[cx + 1, 10] = OUTLINE
            px[cx, 11] = OUTLINE
            px[cx - 1, 12] = OUTLINE
            px[cx + 1, 12] = OUTLINE
        # Tiny wavy dizzy mouth
        for (x, y) in [(14, 15), (15, 16), (16, 15), (17, 16), (18, 15)]:
            px[x, y] = OUTLINE
        # Rosy flustered cheeks
        for (x, y) in [(11, 13), (12, 13), (20, 13), (21, 13)]:
            px[x, y] = PINK
    else:
        # Recovering > < blink eyes
        px[12, 10] = OUTLINE; px[13, 11] = OUTLINE; px[12, 12] = OUTLINE
        px[20, 10] = OUTLINE; px[19, 11] = OUTLINE; px[20, 12] = OUTLINE

    # Orbiting dizzy halo ring + 2 spinning stars above head (y=2..4)
    if phase == 0:
        add_star(im, 9, 3, STAR_GOLD)
        add_star(im, 23, 4, STAR_ROSE)
        px[16, 2] = STAR_GOLD
    elif phase == 1:
        add_star(im, 14, 2, STAR_ROSE)
        add_star(im, 24, 3, STAR_GOLD)
        px[8, 4] = STAR_ROSE
    else:
        add_star(im, 19, 2, STAR_GOLD)
        px[11, 3] = STAR_ROSE
        px[23, 3] = STAR_GOLD
    return im


def build_splat_tile() -> Image.Image:
    """Hilarious flat pancake impact frame on landing from a very high drop!"""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Wide squashed pancake body lying flat along y=22..29
    d.rounded_rectangle([2, 22, 29, 29], radius=4, fill=WHITE, outline=OUTLINE)
    d.line([(4, 28), (27, 28)], fill=SHADE)
    # Splayed paws peeking far left & right
    d.rounded_rectangle([0, 26, 4, 29], radius=1, fill=WHITE, outline=OUTLINE)
    d.rounded_rectangle([27, 26, 31, 29], radius=1, fill=WHITE, outline=OUTLINE)
    # Flattened wide head peeking above body
    d.rounded_rectangle([8, 17, 23, 25], radius=4, fill=WHITE, outline=OUTLINE)
    # Flattened splayed ears
    d.polygon([(6, 20), (4, 15), (10, 18)], fill=WHITE, outline=OUTLINE)
    d.polygon([(22, 18), (27, 15), (25, 20)], fill=WHITE, outline=OUTLINE)
    d.line([(9, 19), (22, 19)], fill=WHITE)
    d.line([(9, 24), (22, 24)], fill=WHITE)
    d.point((7, 17), fill=PINK)
    d.point((24, 17), fill=PINK)
    # Shut tight > < impact eyes + tiny pink nose
    px = im.load()
    px[11, 20] = OUTLINE; px[12, 21] = OUTLINE; px[11, 22] = OUTLINE
    px[20, 20] = OUTLINE; px[19, 21] = OUTLINE; px[20, 22] = OUTLINE
    px[15, 22] = PINK; px[16, 22] = PINK
    # Little dust puffs flying off both sides!
    for (x, y) in [(1, 21), (2, 20), (3, 21), (28, 21), (29, 20), (30, 21)]:
        px[x, y] = SHADE
    # Tiny impact star pop above head
    add_star(im, 16, 13, STAR_GOLD)
    return im


def add_anger_mark(im: Image.Image, ox: int, oy: int, big: bool = False):
    """Tiny cute anime anger vein puff 💢 in rose-red."""
    d = ImageDraw.Draw(im)
    col = HEART
    if not big:
        for dx, dy in [(0,1),(1,1),(1,0), (3,0),(3,1),(4,1), (0,3),(1,3),(1,4), (3,4),(3,3),(4,3)]:
            if 0 <= ox + dx < 32 and 0 <= oy + dy < 32:
                d.point((ox + dx, oy + dy), fill=col)
    else:
        for dx, dy in [(0,2),(1,2),(2,1),(2,0), (4,0),(4,1),(5,2),(6,2), (0,4),(1,4),(2,5),(2,6), (4,6),(4,5),(5,4),(6,4)]:
            if 0 <= ox + dx < 32 and 0 <= oy + dy < 32:
                d.point((ox + dx, oy + dy), fill=col)


def build_sulk_tile(front: Image.Image, big: bool = False) -> Image.Image:
    """Grumpy pouting white cat with furrowed brows, flat pout, puffed cheeks & 💢!"""
    im = front.copy()
    px = im.load()
    # Furrowed angry brows slanting inward above eyes (x=13, 19; y=10..12)
    px[11, 9] = OUTLINE; px[12, 10] = OUTLINE
    px[21, 9] = OUTLINE; px[20, 10] = OUTLINE
    # Flat grumpy mouth line replacing smile
    for x in (14, 15, 16, 17, 18):
        px[x, 15] = OUTLINE
    # Puffed rosy cheeks
    for (x, y) in [(11, 13), (12, 13), (12, 14), (20, 13), (21, 13), (20, 14)]:
        px[x, y] = PINK
    # Cute anger puff on top-right
    add_anger_mark(im, 23 if big else 24, 1 if big else 2, big=big)
    return im


def build_headpat_tile(front: Image.Image, relieved: bool = False) -> Image.Image:
    """Gentle soothing headpat frame: softly closed forgiving eyes + blush (+ tiny heart when forgiven!)."""
    im = front.copy()
    px = im.load()
    for cx in (13, 19):
        for y in (10, 11, 12):
            px[cx, y] = WHITE
        if relieved:
            px[cx, 10] = OUTLINE; px[cx - 1, 11] = OUTLINE; px[cx + 1, 11] = OUTLINE
        else:
            for dx in (-1, 0, 1):
                px[cx + dx, 11] = OUTLINE
    # Soft hand/pat sparkle bar right above head!
    if not relieved:
        for x in (12, 13, 14, 15, 16, 17, 18, 19):
            px[x, 3] = STAR_GOLD
        px[14, 2] = STAR_GOLD; px[15, 2] = STAR_GOLD; px[16, 2] = STAR_GOLD
    else:
        add_heart(im, 24, 2)
    return im


def main():
    raw = Image.open(RAW_GIF).convert("RGBA")
    sheet = Image.new("RGBA", (256, 192), CLEAR)  # 8x6 tiles of 32x32

    # Recolor all 32 base MIT oneko tiles
    for row in range(4):
        for col in range(8):
            t = recolor_oneko_tile(crop_tile(raw, col, row))
            if (col, row) == (3, 3):
                add_ear_pink_and_blush_front(t)
            elif (col, row) in ((2, 0), (2, 1)):
                # Softly tint the floating Zz letters in vintage dusty rose
                px = t.load()
                for y in range(0, 14):
                    for x in range(0, 22):
                        if px[x, y] == OUTLINE:
                            px[x, y] = ZZZ_COL
            paste_tile(sheet, t, col, row)

    front = crop_tile(sheet, 3, 3)

    # Row 4: 8 brand-new expressive pixel white cat frames!
    paste_tile(sheet, build_blink_tile(front), 0, 4)
    paste_tile(sheet, build_happy_tile(front, heart_y=2), 1, 4)
    paste_tile(sheet, build_happy_tile(front, heart_y=0), 2, 4)
    paste_tile(sheet, build_tail_wag_tile(front), 3, 4)
    paste_tile(sheet, build_loaf_tile(), 4, 4)
    paste_tile(sheet, build_stretch_tile(), 5, 4)
    paste_tile(sheet, build_drag_tile(-1), 6, 4)
    paste_tile(sheet, build_drag_tile(1), 7, 4)

    # Row 5: High-fall dizzy / stunned & pancake splat expressions (v46)!
    paste_tile(sheet, build_dizzy_tile(front, phase=0), 0, 5)
    paste_tile(sheet, build_dizzy_tile(front, phase=1), 1, 5)
    paste_tile(sheet, build_dizzy_tile(front, phase=2), 2, 5)
    paste_tile(sheet, build_splat_tile(), 3, 5)
    paste_tile(sheet, build_sulk_tile(front, big=False), 4, 5)
    paste_tile(sheet, build_sulk_tile(front, big=True), 5, 5)
    paste_tile(sheet, build_headpat_tile(front, relieved=False), 6, 5)
    paste_tile(sheet, build_headpat_tile(front, relieved=True), 7, 5)

    sheet_path = os.path.join(OUT_DIR, "white_cat_sheet.png")
    sheet.save(sheet_path)

    house_open = build_cat_house(closed=False)
    house_closed = build_cat_house(closed=True)
    house_open.save(os.path.join(OUT_DIR, "cat_house_open.png"))
    house_closed.save(os.path.join(OUT_DIR, "cat_house_closed.png"))

    # Previews for visual QA
    sheet.resize((sheet.width * 4, sheet.height * 4), Image.NEAREST).save(os.path.join(PREVIEW_DIR, "white_cat_sheet_preview.png"))
    ho = Image.new("RGBA", (136, 56), (250, 243, 243, 255))
    ho.paste(house_open, (2, 0), house_open)
    ho.paste(house_closed, (70, 0), house_closed)
    ho.resize((ho.width * 4, ho.height * 4), Image.NEAREST).save(os.path.join(PREVIEW_DIR, "cat_house_preview.png"))

    print(f"Saved {sheet_path} ({os.path.getsize(sheet_path)/1024:.1f} KB)")
    print("Saved cat_house_open.png & cat_house_closed.png")


if __name__ == "__main__":
    main()
