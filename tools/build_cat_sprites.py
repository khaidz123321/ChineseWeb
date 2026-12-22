"""
Build enriched 2D pixel-art White Cat sprite sheet (from MIT oneko.gif base)
plus matching 2D pixel Cat House sprites in Vintage Dusty Rose palette.
Outputs:
  - static/img/cat/white_cat_sheet.png (256x256, 8x8 grid of 32x32 tiles)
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
BOWL_MAIN = (224, 166, 179, 255)  # pastel ceramic dusty rose bowl
BOWL_HI = (246, 214, 221, 255)    # ceramic rim highlight
BOWL_SH = (182, 118, 134, 255)    # ceramic shadow
BOWL_IN = (118, 86, 94, 255)      # bowl dark interior
KIBBLE = (196, 132, 72, 255)      # golden toasted kibble
KIBBLE_HI = (228, 172, 108, 255)  # kibble highlight
KIBBLE_DK = (142, 88, 46, 255)    # kibble shadow
FISH = (240, 126, 126, 255)       # cute coral-pink fish biscuit
FISH_HI = (252, 182, 182, 255)
SWEAT = (132, 198, 232, 255)      # crisp pastel sweat drop (fat panting)
GLOOM = (138, 158, 192, 255)      # muted blue gloom lines (thin/tired)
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


def build_sniff_tile(phase: int = 0) -> Image.Image:
    """Side-view white cat leaning forward/down sniffing food bowl on the right!"""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    dy = 1 if phase == 1 else 0
    # Upright tail gently curled back-left
    d.line([(6, 17), (3, 9)], fill=OUTLINE, width=3)
    d.line([(6, 17), (3, 9)], fill=WHITE, width=1)
    # Body leaning forward right
    d.rounded_rectangle([5, 16, 21, 27], radius=4, fill=WHITE, outline=OUTLINE)
    # Hind & front legs planted on floor
    d.rounded_rectangle([6, 24, 10, 29], radius=1, fill=WHITE, outline=OUTLINE)
    d.rounded_rectangle([16, 24, 20, 29], radius=1, fill=WHITE, outline=OUTLINE)
    # Lowered curious head leaning down toward bowl on right
    d.rounded_rectangle([17, 16 + dy, 28, 25 + dy], radius=4, fill=WHITE, outline=OUTLINE)
    d.polygon([(19, 17 + dy), (20, 11 + dy), (23, 16 + dy)], fill=WHITE, outline=OUTLINE)
    d.polygon([(24, 16 + dy), (27, 11 + dy), (27, 17 + dy)], fill=WHITE, outline=OUTLINE)
    d.line([(18, 18 + dy), (20, 23 + dy)], fill=WHITE)
    d.line([(20, 17 + dy), (26, 17 + dy)], fill=WHITE)
    d.point((21, 14 + dy), fill=PINK)
    d.point((26, 14 + dy), fill=PINK)
    # Focused sniffing eye & twitching pink nose right at front!
    px = im.load()
    px[24, 20 + dy] = OUTLINE
    px[25, 20 + dy] = OUTLINE
    px[28, 22 + dy] = PINK
    # Little sniff wiggle line
    px[30, 21 + dy] = STAR_ROSE if phase == 1 else SHADE
    if phase == 1:
        px[30, 23 + dy] = SHADE
    return im


def build_eat_tile(phase: int = 0) -> Image.Image:
    """White cat munching happily down at food bowl (head dipped vs chewing with crumbs!)."""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Crouched comfy eating body facing right
    d.line([(6, 18), (4, 12)], fill=OUTLINE, width=3)
    d.line([(6, 18), (4, 12)], fill=WHITE, width=1)
    d.rounded_rectangle([5, 17, 21, 28], radius=4, fill=WHITE, outline=OUTLINE)
    d.rounded_rectangle([6, 25, 10, 29], radius=1, fill=WHITE, outline=OUTLINE)
    d.rounded_rectangle([15, 25, 19, 29], radius=1, fill=WHITE, outline=OUTLINE)
    # Head dipped low in phase 0, slightly lifted chewing in phase 1!
    hy = 19 if phase == 0 else 16
    d.rounded_rectangle([18, hy, 28, hy + 8], radius=3, fill=WHITE, outline=OUTLINE)
    d.polygon([(20, hy + 1), (21, hy - 4), (24, hy)], fill=WHITE, outline=OUTLINE)
    d.polygon([(24, hy), (27, hy - 4), (27, hy + 1)], fill=WHITE, outline=OUTLINE)
    d.line([(18, hy + 1), (20, hy + 6)], fill=WHITE)
    d.line([(21, hy + 1), (26, hy + 1)], fill=WHITE)
    d.point((22, hy - 1), fill=PINK)
    d.point((26, hy - 1), fill=PINK)
    px = im.load()
    # Happy closed eating eye
    px[23, hy + 4] = OUTLINE; px[24, hy + 4] = OUTLINE; px[25, hy + 3] = OUTLINE
    px[28, hy + 5] = PINK
    # Chewing crumbs popping in phase 1!
    if phase == 1:
        px[29, hy + 7] = KIBBLE
        px[30, hy + 5] = KIBBLE_HI
        px[27, hy + 9] = KIBBLE_DK
    return im


def build_lick_lips_tile(front: Image.Image) -> Image.Image:
    """Proud satisfied cat licking its lips with a cute tiny pink tongue!"""
    im = front.copy()
    px = im.load()
    for cx in (13, 19):
        for y in (10, 11, 12):
            px[cx, y] = WHITE
        px[cx, 10] = OUTLINE; px[cx - 1, 11] = OUTLINE; px[cx + 1, 11] = OUTLINE
    # Cute little pink tongue sticking out right side of mouth!
    for (x, y) in [(17, 15), (18, 15), (18, 16)]:
        px[x, y] = FISH
    px[17, 16] = PINK
    return im


def build_full_happy_tile(front: Image.Image) -> Image.Image:
    """Plump contented full-belly cat with blissful closed eyes & sparkles!"""
    im = front.copy()
    d = ImageDraw.Draw(im)
    px = im.load()
    for cx in (13, 19):
        for y in (10, 11, 12):
            px[cx, y] = WHITE
        for dx in (-1, 0, 1):
            px[cx + dx, 12] = OUTLINE
    # Slightly rounder happy tummy tint
    d.ellipse([12, 20, 20, 27], fill=WHITE, outline=SHADE)
    add_star(im, 8, 5, STAR_GOLD)
    add_star(im, 24, 5, STAR_ROSE)
    return im


def build_hungry_beg_tile(front: Image.Image, phase: int = 0) -> Image.Image:
    """Big sparkling pleading eyes + cute tiny floating fish thought bubble!"""
    im = front.copy()
    px = im.load()
    # Bigger sparkly pleading eyes with bright white glint
    for cx in (13, 19):
        for dy in (0, 1, 2):
            for dx in (-1, 0):
                px[cx + dx, 10 + dy] = OUTLINE
        px[cx - 1, 10] = WHITE  # big anime sparkle glint!
    # Tiny open 'meow?' mouth
    px[15, 15] = PINK; px[16, 15] = OUTLINE; px[16, 16] = FISH
    # Raised tiny begging paw in phase 1!
    if phase == 1:
        for y in (20, 21, 22):
            px[9, y] = WHITE
            px[8, y] = OUTLINE
        px[9, 19] = OUTLINE
    # Tiny pixel fish floating above-right!
    fy = 2 if phase == 0 else 1
    for (x, y) in [(24, fy+2), (25, fy+1), (26, fy+1), (27, fy+2), (25, fy+3), (26, fy+3), (28, fy+2), (29, fy+1), (29, fy+3)]:
        if 0 <= x < 32 and 0 <= y < 32:
            px[x, y] = FISH
    if 0 <= fy + 2 < 32:
        px[25, fy + 2] = OUTLINE
        px[26, fy + 2] = FISH_HI
    return im


def build_food_bowl(level: int = 2) -> Image.Image:
    """
    Cute 40x28 pixel ceramic cat food bowl matching Vintage Dusty Rose palette.
    level: 2 = full (kibble mound + fish biscuit), 1 = half, 0 = empty
    """
    im = Image.new("RGBA", (40, 28), CLEAR)
    d = ImageDraw.Draw(im)

    # Outer bowl base shadow
    d.ellipse([5, 21, 34, 27], fill=(170, 146, 152, 95))
    # Ceramic bowl trapezoidal body
    body_pts = [(5, 11), (34, 11), (31, 24), (8, 24)]
    d.polygon(body_pts, fill=BOWL_MAIN, outline=OUTLINE)
    # Right ceramic shadow & left highlight
    d.polygon([(27, 12), (33, 12), (30, 23), (25, 23)], fill=BOWL_SH)
    d.line([(7, 13), (9, 22)], fill=BOWL_HI, width=2)
    # Cute mini cream fish emblem centered on front of bowl!
    for (x, y) in [(17, 18), (18, 17), (19, 17), (20, 18), (18, 19), (19, 19), (21, 18), (22, 17), (22, 19)]:
        d.point((x, y), fill=WHITE)
    d.point((18, 18), fill=BOWL_SH)

    # Bowl rim ellipse (open top)
    d.ellipse([4, 7, 35, 15], fill=BOWL_HI, outline=OUTLINE)
    d.ellipse([7, 9, 32, 14], fill=BOWL_IN, outline=OUTLINE)

    if level == 2:
        # Heaping golden kibble mound + coral-pink fish biscuit on top!
        d.ellipse([8, 4, 31, 13], fill=KIBBLE, outline=OUTLINE)
        # Individual toasted kibble bumps
        for (kx, ky) in [(11, 8), (15, 6), (20, 5), (25, 7), (27, 9), (13, 10), (19, 9), (23, 10)]:
            d.point((kx, ky), fill=KIBBLE_HI)
        for (kx, ky) in [(12, 11), (17, 11), (22, 11), (26, 11)]:
            d.point((kx, ky), fill=KIBBLE_DK)
        # Cute coral-pink fish cracker sticking out on right!
        for (fx, fy) in [(22, 4), (23, 3), (24, 3), (25, 4), (23, 5), (24, 5), (26, 4), (27, 3), (27, 5)]:
            d.point((fx, fy), fill=FISH)
        d.point((23, 4), fill=OUTLINE)
        # Subtle savory steam wisps above full bowl
        d.point((14, 2), fill=WHITE)
        d.point((15, 1), fill=SHADE)
        d.point((21, 1), fill=WHITE)
    elif level == 1:
        # Half-eaten low kibble layer
        d.ellipse([10, 8, 29, 13], fill=KIBBLE, outline=KIBBLE_DK)
        for (kx, ky) in [(13, 10), (18, 9), (23, 10), (26, 11)]:
            d.point((kx, ky), fill=KIBBLE_HI)
    else:
        # Empty clean interior with tiny paw mark/crumbs
        d.point((16, 12), fill=KIBBLE_DK)
        d.point((22, 11), fill=KIBBLE_DK)
        d.ellipse([11, 10, 28, 13], fill=(148, 112, 122, 255))
        d.point((16, 12), fill=KIBBLE_DK)

    return im


def build_fat_idle_tile(pant: bool = False) -> Image.Image:
    """Super plump, round chubby sitting white cat (double chin + wide belly!)."""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Curled tail tucked tight against chubby right side (connected!)
    d.line([(24, 25), (29, 24)], fill=OUTLINE, width=3)
    d.line([(23, 25), (28, 24)], fill=WHITE, width=1)
    d.point((29, 24), fill=OUTLINE)
    # Huge round chonk body (x=4..27, y=13..29)
    d.ellipse([4, 13, 27, 29], fill=WHITE, outline=OUTLINE)
    # Soft bottom belly shade
    d.arc([6, 16, 25, 28], start=15, end=165, fill=SHADE, width=2)
    # Tiny tucked front paws squished under big tummy
    d.rounded_rectangle([9, 26, 13, 29], radius=1, fill=WHITE, outline=OUTLINE)
    d.rounded_rectangle([18, 26, 22, 29], radius=1, fill=WHITE, outline=OUTLINE)
    # Wide squishy round head merged softly into chubby shoulders
    d.rounded_rectangle([6, 6, 25, 19], radius=6, fill=WHITE, outline=OUTLINE)
    # Small pointy ears perched on wide head
    d.polygon([(7, 9), (8, 3), (12, 7)], fill=WHITE, outline=OUTLINE)
    d.polygon([(19, 7), (23, 3), (24, 9)], fill=WHITE, outline=OUTLINE)
    # Erase interior seam between head/ears/body for plush seamless fur
    d.line([(8, 8), (23, 8)], fill=WHITE)
    d.line([(9, 18), (22, 18)], fill=WHITE)
    d.line([(10, 19), (21, 19)], fill=WHITE)
    # Inner pink ears
    d.point((9, 6), fill=PINK)
    d.point((22, 6), fill=PINK)
    # Double-chin soft blush crease!
    d.line([(13, 19), (18, 19)], fill=SHADE)
    # Plump rosy cheeks
    for (x, y) in [(8, 14), (9, 14), (9, 15), (22, 14), (23, 14), (22, 15)]:
        d.point((x, y), fill=PINK)
    px = im.load()
    if pant:
        # Tired > < eyes + open panting mouth w/ tiny tongue + sweat drop!
        px[11, 11] = OUTLINE; px[12, 12] = OUTLINE; px[11, 13] = OUTLINE
        px[20, 11] = OUTLINE; px[19, 12] = OUTLINE; px[20, 13] = OUTLINE
        px[15, 14] = PINK; px[16, 14] = PINK
        px[15, 15] = OUTLINE; px[16, 15] = OUTLINE
        px[15, 16] = FISH; px[16, 16] = FISH
        # Cute pastel sweat drop flying right side of head!
        for (sx, sy) in [(26, 6), (26, 7), (27, 7), (26, 8), (27, 8)]:
            px[sx, sy] = SWEAT
        px[26, 7] = WHITE
        # Slightly flushed puffed belly line
        d.arc([10, 21, 21, 26], start=10, end=170, fill=SHADE)
    else:
        # Sleepy satisfied heavy-lidded eyes + cute nose
        d.line([(11, 12), (13, 12)], fill=OUTLINE)
        d.line([(18, 12), (20, 12)], fill=OUTLINE)
        px[15, 14] = PINK; px[16, 14] = PINK
        px[14, 15] = OUTLINE; px[15, 16] = OUTLINE; px[16, 16] = OUTLINE; px[17, 15] = OUTLINE
    return im


def build_fat_roll_tile() -> Image.Image:
    """Hilarious lazy fat snowball flopped sideways on its plush belly!"""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Huge marshmallow belly flopped across x=3..28, y=15..29
    d.ellipse([3, 15, 28, 29], fill=WHITE, outline=OUTLINE)
    d.arc([6, 19, 25, 28], start=15, end=165, fill=SHADE, width=2)
    # Lazy tiny paws poking out top-right and front-left
    d.rounded_rectangle([19, 24, 24, 29], radius=1, fill=WHITE, outline=OUTLINE)
    d.rounded_rectangle([25, 21, 30, 25], radius=1, fill=WHITE, outline=OUTLINE)
    # Chubby head pillowed low on left side
    d.ellipse([2, 13, 15, 25], fill=WHITE, outline=OUTLINE)
    d.polygon([(3, 15), (4, 9), (8, 13)], fill=WHITE, outline=OUTLINE)
    d.polygon([(9, 13), (12, 9), (14, 15)], fill=WHITE, outline=OUTLINE)
    d.line([(4, 14), (12, 14)], fill=WHITE)
    d.line([(13, 17), (13, 23)], fill=WHITE)
    d.line([(14, 18), (14, 22)], fill=WHITE)
    d.point((5, 12), fill=PINK)
    d.point((11, 12), fill=PINK)
    # Too-lazy-to-care squinted eyes + rosy blush
    d.line([(5, 18), (7, 18)], fill=OUTLINE)
    d.line([(9, 18), (11, 18)], fill=OUTLINE)
    d.point((8, 20), fill=PINK)
    d.point((5, 20), fill=PINK)
    d.point((11, 20), fill=PINK)
    # Little lazy curled tail on right
    d.arc([24, 15, 30, 22], start=250, end=80, fill=OUTLINE)
    # Tiny sweat/sigh dot
    d.point((19, 12), fill=SHADE)
    d.point((21, 11), fill=SHADE)
    return im


def build_fat_walk_tile(step: int = 0) -> Image.Image:
    """Side-view waddling chubby white cat facing right (low round tummy!)."""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    dy = 1 if step == 1 else 0
    # Short bobbing tail on back-left
    d.line([(5, 18 + dy), (2, 13 + dy)], fill=OUTLINE, width=3)
    d.line([(5, 18 + dy), (2, 13 + dy)], fill=WHITE, width=1)
    # Stubby legs stepping slightly
    lx1 = 8 if step == 0 else 10
    lx2 = 18 if step == 0 else 16
    d.rounded_rectangle([lx1, 24, lx1 + 4, 29], radius=1, fill=WHITE, outline=OUTLINE)
    d.rounded_rectangle([lx2, 24, lx2 + 4, 29], radius=1, fill=WHITE, outline=OUTLINE)
    # Heavy round barrel belly hanging low!
    d.ellipse([4, 13 + dy, 24, 27 + dy], fill=WHITE, outline=OUTLINE)
    d.arc([6, 18 + dy, 22, 26 + dy], start=15, end=165, fill=SHADE, width=1)
    # Cute chubby head tucked forward right
    d.rounded_rectangle([17, 12 + dy, 28, 22 + dy], radius=4, fill=WHITE, outline=OUTLINE)
    d.polygon([(18, 13 + dy), (19, 8 + dy), (22, 12 + dy)], fill=WHITE, outline=OUTLINE)
    d.polygon([(23, 12 + dy), (26, 8 + dy), (27, 13 + dy)], fill=WHITE, outline=OUTLINE)
    d.line([(17, 15 + dy), (19, 20 + dy)], fill=WHITE)
    d.line([(20, 13 + dy), (26, 13 + dy)], fill=WHITE)
    d.point((20, 11 + dy), fill=PINK)
    d.point((25, 11 + dy), fill=PINK)
    px = im.load()
    px[23, 16 + dy] = OUTLINE; px[24, 16 + dy] = OUTLINE
    px[27, 18 + dy] = PINK
    px[25, 18 + dy] = PINK
    if step == 1:
        # Little sweat drop from waddling so hard!
        px[28, 8] = SWEAT; px[28, 9] = SWEAT; px[29, 9] = SWEAT
    return im


def build_thin_idle_tile() -> Image.Image:
    """Slimmer, tired, droopy-eared skinny white cat with subtle blue gloom lines."""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Connected thin low drooping tail
    d.line([(19, 26), (26, 28)], fill=OUTLINE, width=3)
    d.line([(19, 26), (25, 28)], fill=WHITE, width=1)
    d.point((26, 28), fill=OUTLINE)
    # Narrow slender body (x=11..20 vs fat x=4..27!)
    d.rounded_rectangle([11, 16, 20, 29], radius=4, fill=WHITE, outline=OUTLINE)
    # Skinny front paws & faint inner rib-tuck lines
    d.line([(14, 23), (14, 28)], fill=SHADE)
    d.line([(17, 23), (17, 28)], fill=SHADE)
    d.point((15, 28), fill=OUTLINE)
    d.point((16, 28), fill=OUTLINE)
    # Small slim head
    d.rounded_rectangle([10, 8, 21, 18], radius=4, fill=WHITE, outline=OUTLINE)
    d.line([(12, 17), (19, 17)], fill=WHITE)
    # Droopy sad ears angled outward/downward (connected cleanly!)
    d.polygon([(11, 10), (6, 9), (11, 14)], fill=WHITE, outline=OUTLINE)
    d.polygon([(20, 10), (25, 9), (20, 14)], fill=WHITE, outline=OUTLINE)
    d.line([(11, 11), (11, 13)], fill=WHITE)
    d.line([(20, 11), (20, 13)], fill=WHITE)
    d.point((9, 11), fill=PINK)
    d.point((22, 11), fill=PINK)
    # Tired half-closed downcast eyes + faint frown
    px = im.load()
    for cx in (13, 18):
        px[cx - 1, 12] = SHADE
        px[cx, 12] = SHADE
        px[cx - 1, 13] = OUTLINE
        px[cx, 13] = OUTLINE
    px[15, 14] = PINK; px[16, 14] = PINK
    px[14, 16] = OUTLINE; px[15, 15] = OUTLINE; px[16, 15] = OUTLINE; px[17, 16] = OUTLINE
    # Soft vertical gloom lines on top-left
    for gx, gy1, gy2 in [(5, 3, 7), (7, 2, 8), (9, 4, 7)]:
        d.line([(gx, gy1), (gx, gy2)], fill=GLOOM)
    return im


def build_thin_slump_tile() -> Image.Image:
    """Exhausted, lethargic skinny cat slumped flat on the ledge (ủ rũ, mệt mỏi)."""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Connected limp thin tail lying flat on floor
    d.line([(22, 26), (29, 27)], fill=OUTLINE, width=3)
    d.line([(22, 26), (28, 27)], fill=WHITE, width=1)
    d.point((29, 27), fill=OUTLINE)
    # Thin slumped body flat on edge (y=21..28)
    d.rounded_rectangle([6, 21, 24, 28], radius=3, fill=WHITE, outline=OUTLINE)
    d.line([(8, 27), (22, 27)], fill=SHADE)
    # Low heavy head resting on front paws
    d.rounded_rectangle([3, 19, 14, 28], radius=3, fill=WHITE, outline=OUTLINE)
    # Droopy ears sagging flat
    d.polygon([(4, 21), (1, 19), (7, 21)], fill=WHITE, outline=OUTLINE)
    d.polygon([(11, 21), (15, 19), (13, 22)], fill=WHITE, outline=OUTLINE)
    d.line([(12, 22), (12, 26)], fill=WHITE)
    d.line([(5, 21), (10, 21)], fill=WHITE)
    # Tired closed eyes + tiny sigh puff
    d.line([(5, 24), (7, 24)], fill=OUTLINE)
    d.line([(9, 24), (11, 24)], fill=OUTLINE)
    d.point((8, 25), fill=PINK)
    # Subtle blue gloom lines above slumped back
    for gx, gy1, gy2 in [(16, 13, 18), (18, 12, 19), (20, 14, 18)]:
        d.line([(gx, gy1), (gx, gy2)], fill=GLOOM)
    # Tiny exhale sigh dots near nose
    d.point((1, 25), fill=GLOOM)
    d.point((2, 24), fill=SHADE)
    return im


def build_thin_walk_tile() -> Image.Image:
    """Slender tired cat trudging slowly right with lowered head & droopy tail."""
    im = Image.new("RGBA", (32, 32), CLEAR)
    d = ImageDraw.Draw(im)
    # Connected low dragging tail
    d.line([(7, 20), (2, 25)], fill=OUTLINE, width=3)
    d.line([(7, 20), (3, 24)], fill=WHITE, width=1)
    # Narrow thin body slightly hunched
    d.rounded_rectangle([6, 17, 21, 23], radius=3, fill=WHITE, outline=OUTLINE)
    # Crisp slender white legs with plum outline
    for lx in (8, 17):
        d.rectangle([lx, 22, lx + 2, 29], fill=WHITE, outline=OUTLINE)
    d.line([(9, 22), (9, 23)], fill=WHITE)
    d.line([(18, 22), (18, 23)], fill=WHITE)
    # Lowered tired head
    d.rounded_rectangle([18, 16, 28, 25], radius=4, fill=WHITE, outline=OUTLINE)
    d.polygon([(19, 17), (17, 13), (22, 16)], fill=WHITE, outline=OUTLINE)
    d.polygon([(24, 16), (27, 13), (27, 18)], fill=WHITE, outline=OUTLINE)
    d.line([(18, 18), (20, 22)], fill=WHITE)
    d.line([(20, 17), (26, 17)], fill=WHITE)
    px = im.load()
    px[23, 20] = OUTLINE; px[24, 21] = OUTLINE; px[25, 21] = OUTLINE
    px[27, 22] = PINK
    # Faint gloom lines above head
    d.line([(21, 9), (21, 12)], fill=GLOOM)
    d.line([(23, 8), (23, 12)], fill=GLOOM)
    return im


def main():
    raw = Image.open(RAW_GIF).convert("RGBA")
    sheet = Image.new("RGBA", (256, 256), CLEAR)  # 8x8 tiles of 32x32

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

    # Row 6: Authentic feeding, sniffing, chewing, lip-licking, full & hungry-begging frames (v49)!
    paste_tile(sheet, build_sniff_tile(phase=0), 0, 6)
    paste_tile(sheet, build_sniff_tile(phase=1), 1, 6)
    paste_tile(sheet, build_eat_tile(phase=0), 2, 6)
    paste_tile(sheet, build_eat_tile(phase=1), 3, 6)
    paste_tile(sheet, build_lick_lips_tile(front), 4, 6)
    paste_tile(sheet, build_full_happy_tile(front), 5, 6)
    paste_tile(sheet, build_hungry_beg_tile(front, phase=0), 6, 6)
    paste_tile(sheet, build_hungry_beg_tile(front, phase=1), 7, 6)

    # Row 7: Body condition states — chubby/fat (lazy, panting, rolling, waddling) & thin (slumped, droopy, trudging) (v50)!
    paste_tile(sheet, build_fat_idle_tile(pant=False), 0, 7)
    paste_tile(sheet, build_fat_idle_tile(pant=True), 1, 7)
    paste_tile(sheet, build_fat_roll_tile(), 2, 7)
    paste_tile(sheet, build_fat_walk_tile(step=0), 3, 7)
    paste_tile(sheet, build_fat_walk_tile(step=1), 4, 7)
    paste_tile(sheet, build_thin_idle_tile(), 5, 7)
    paste_tile(sheet, build_thin_slump_tile(), 6, 7)
    paste_tile(sheet, build_thin_walk_tile(), 7, 7)

    sheet_path = os.path.join(OUT_DIR, "white_cat_sheet.png")
    sheet.save(sheet_path)

    house_open = build_cat_house(closed=False)
    house_closed = build_cat_house(closed=True)
    house_open.save(os.path.join(OUT_DIR, "cat_house_open.png"))
    house_closed.save(os.path.join(OUT_DIR, "cat_house_closed.png"))

    # Draggable ceramic pixel food bowls (full / half / empty)
    bowls = [build_food_bowl(2), build_food_bowl(1), build_food_bowl(0)]
    bowls[0].save(os.path.join(OUT_DIR, "food_bowl_full.png"))
    bowls[1].save(os.path.join(OUT_DIR, "food_bowl_half.png"))
    bowls[2].save(os.path.join(OUT_DIR, "food_bowl_empty.png"))

    bp = Image.new("RGBA", (136, 30), (250, 243, 243, 255))
    bp.paste(bowls[0], (2, 1), bowls[0])
    bp.paste(bowls[1], (48, 1), bowls[1])
    bp.paste(bowls[2], (94, 1), bowls[2])
    bp.resize((bp.width * 4, bp.height * 4), Image.NEAREST).save(os.path.join(PREVIEW_DIR, "food_bowl_preview.png"))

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
