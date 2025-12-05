WIDTH = 1280
HEIGHT = 720
LEVEL_W = 4800
GRAVITY = 2200

PLATFORMS_DEFAULT = [
    (0, 660, 1600, 200),
    (1600, 660, 1600, 200),
    (3200, 660, 1600, 200),
    (340, 560, 180, 24),
    (880, 500, 220, 24),
    (1750, 560, 180, 24),
    (2200, 480, 260, 24),
    (3000, 560, 180, 24),
    (3500, 500, 220, 24),
]

CITY_PLATFORMS = {
    'Mumbai': PLATFORMS_DEFAULT,
    'NewDelhi': [
        (0, 660, 1600, 200), (1600, 660, 1600, 200), (3200, 660, 1600, 200),
        (420, 560, 220, 24), (980, 520, 200, 24), (1820, 560, 200, 24),
        (2400, 500, 240, 24), (3120, 560, 220, 24), (3700, 520, 220, 24)
    ],
    'Varanasi': [
        (0, 660, 1600, 200), (1600, 660, 1600, 200), (3200, 660, 1600, 200),
        (300, 580, 180, 24), (740, 540, 180, 24), (1180, 500, 200, 24),
        (2100, 520, 180, 24), (2680, 500, 220, 24), (3400, 540, 200, 24)
    ],
    'Hyderabad': [
        (0, 660, 1600, 200), (1600, 660, 1600, 200), (3200, 660, 1600, 200),
        (360, 560, 200, 24), (920, 520, 200, 24), (1700, 560, 180, 24),
        (2300, 500, 260, 24), (3020, 560, 200, 24), (3580, 520, 240, 24)
    ],
    'Chennai': [
        (0, 660, 1600, 200), (1600, 660, 1600, 200), (3200, 660, 1600, 200),
        (320, 560, 160, 24), (860, 520, 220, 24), (1680, 560, 200, 24),
        (2260, 500, 240, 24), (2980, 560, 160, 24), (3500, 520, 180, 24)
    ],
    'Bangalore': [
        (0, 660, 1600, 200), (1600, 660, 1600, 200), (3200, 660, 1600, 200),
        (380, 560, 200, 24), (940, 520, 220, 24), (1760, 560, 200, 24),
        (2360, 500, 240, 24), (3080, 560, 200, 24), (3660, 520, 220, 24)
    ],
    'Kolkata': [
        (0, 660, 1600, 200), (1600, 660, 1600, 200), (3200, 660, 1600, 200),
        (300, 560, 220, 24), (860, 520, 240, 24), (1700, 560, 220, 24),
        (2320, 500, 260, 24), (3020, 560, 220, 24), (3600, 520, 240, 24)
    ],
    'Punjab': [
        (0, 660, 1600, 200), (1600, 660, 1600, 200), (3200, 660, 1600, 200),
        (280, 560, 180, 24), (820, 520, 200, 24), (1660, 560, 180, 24),
        (2240, 500, 240, 24), (2940, 560, 200, 24), (3520, 520, 220, 24)
    ],
}

def get_platforms(city: str):
    return CITY_PLATFORMS.get(city, PLATFORMS_DEFAULT)

def clamp(v, a, b):
    return a if v < a else b if v > b else v

def rect_collide(ax, ay, aw, ah, bx, by, bw, bh):
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by

def collide_entity(ent, dt, platforms):
    ent.on_ground = False if hasattr(ent, 'on_ground') else False
    for px, py, pw, ph in platforms:
        hx = int(ent.x + ent.vx * dt)
        hy = int(ent.y)
        if rect_collide(hx, hy, int(ent.w), int(ent.h), px, py, pw, ph):
            if ent.vx > 0:
                ent.x = px - ent.w
            elif ent.vx < 0:
                ent.x = px + pw
            ent.vx = 0
        vx = int(ent.x)
        vy = int(ent.y + ent.vy * dt)
        if rect_collide(vx, vy, int(ent.w), int(ent.h), px, py, pw, ph):
            if ent.vy > 0:
                ent.y = py - ent.h
                ent.vy = 0
                if hasattr(ent, 'on_ground'):
                    ent.on_ground = True
            elif ent.vy < 0:
                ent.y = py + ph
                ent.vy = 0
    ent.x = clamp(ent.x, 0, LEVEL_W - ent.w)
    if ent.y > HEIGHT + 400:
        ent.y = 0
        ent.vy = 0
