import math
import pygame

def build_backgrounds(WIDTH, HEIGHT, LEVEL_W, city):
    sky = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    for y in range(HEIGHT):
        t = y/HEIGHT
        r = int(26*(1-t)+11*t)
        g = int(32*(1-t)+14*t)
        b = int(58*(1-t)+26*t)
        pygame.draw.line(sky, (r,g,b), (0,y), (WIDTH,y))
    skyline = pygame.Surface((LEVEL_W, HEIGHT), pygame.SRCALPHA)
    for i in range(0, LEVEL_W, 320):
        h = 180 + math.sin(i * 0.004) * 40
        pygame.draw.rect(skyline, (17, 22, 38), (i, HEIGHT - h - 160, 260, h))
    basey = HEIGHT - 260
    if city == 'Mumbai':
        gx = 1400
        pygame.draw.rect(skyline, (200, 180, 150), (gx - 80, basey - 110, 160, 110))
        pygame.draw.rect(skyline, (170, 150, 120), (gx - 40, basey - 70, 80, 70))
    elif city == 'NewDelhi':
        dx = 1400
        pygame.draw.rect(skyline, (200, 180, 150), (dx - 60, basey - 100, 120, 100))
        pygame.draw.rect(skyline, (170, 150, 120), (dx - 30, basey - 60, 60, 60))
    elif city == 'Varanasi':
        vx = 1400
        pygame.draw.rect(skyline, (210, 190, 140), (vx - 140, basey - 140, 280, 140))
        pygame.draw.rect(skyline, (180, 160, 120), (vx - 40, basey - 80, 80, 80))
    elif city == 'Hyderabad':
        hx = 1400
        pygame.draw.rect(skyline, (220, 200, 160), (hx - 80, basey - 120, 160, 120))
        pygame.draw.rect(skyline, (200, 180, 140), (hx - 20, basey - 160, 40, 40))
        pygame.draw.rect(skyline, (200, 180, 140), (hx - 80, basey - 160, 40, 40))
        pygame.draw.rect(skyline, (200, 180, 140), (hx + 40, basey - 160, 40, 40))
    elif city == 'Chennai':
        cx = 1400
        pygame.draw.rect(skyline, (200, 200, 220), (cx - 40, basey - 180, 80, 180))
    elif city == 'Bangalore':
        bx = 1400
        pygame.draw.rect(skyline, (210, 210, 190), (bx - 160, basey - 140, 320, 140))
        pygame.draw.rect(skyline, (180, 180, 160), (bx - 60, basey - 180, 120, 40))
    elif city == 'Kolkata':
        kx = 1400
        for i in range(-4, 5):
            pygame.draw.rect(skyline, (200, 200, 200), (kx + i*60, basey - 100 - abs(i)*10, 40, 100 + abs(i)*10))
    elif city == 'Punjab':
        px = 1400
        pygame.draw.rect(skyline, (230, 230, 200), (px - 120, basey - 120, 240, 120))
        pygame.draw.circle(skyline, (230, 230, 200), (px, basey - 140), 24)
    flagbar = pygame.Surface((WIDTH, 54), pygame.SRCALPHA)
    pygame.draw.rect(flagbar, (255, 153, 51), (0, 0, WIDTH, 18))
    pygame.draw.rect(flagbar, (255, 255, 255), (0, 18, WIDTH, 18))
    pygame.draw.rect(flagbar, (19, 136, 8), (0, 36, WIDTH, 18))
    cx = WIDTH//2
    cy = 27
    pygame.draw.circle(flagbar, (0, 56, 168), (cx, cy), 9, 2)
    for i in range(24):
        ang = i * (math.pi * 2 / 24)
        x2 = cx + math.cos(ang) * 9
        y2 = cy + math.sin(ang) * 9
        pygame.draw.line(flagbar, (0, 56, 168), (cx, cy), (x2, y2), 1)
    return sky, skyline, flagbar

def draw_india_bg(surf, camx, sky, skyline, flagbar):
    surf.blit(sky, (0,0))
    surf.blit(skyline, (-camx * 0.25, 0))
    surf.blit(flagbar, (0,0))

def draw_platforms(surf, camx, platforms):
    for px, py, pw, ph in platforms:
        base = pygame.Rect(px - camx, py, pw, ph)
        pygame.draw.rect(surf, (42, 49, 79), base)
        pygame.draw.rect(surf, (64, 74, 112), (px - camx, py, pw, 6))
        for i in range(px - camx, px - camx + pw, 32):
            pygame.draw.rect(surf, (36, 42, 68), (i, py + 10, 20, 6))
        pygame.draw.rect(surf, (28, 32, 54), (px - camx, py + ph - 6, pw, 6))
        for j in range(px - camx, px - camx + pw, 160):
            pygame.draw.rect(surf, (30, 36, 62), (j+6, py + 12, 12, ph - 24))

def draw_player(surf, p, camx, ticks=0):
    sx = p.x - camx + p.w/2
    sy = p.y + p.h
    pygame.draw.ellipse(surf, (0,0,0,90), (sx-18, sy-6, 36, 12))
    spr = pygame.Surface((int(p.w), int(p.h)), pygame.SRCALPHA)
    pygame.draw.rect(spr, (12, 18, 30), (0, 0, p.w, p.h))
    state = getattr(p, 'anim_state', 'idle')
    at = getattr(p, 'anim_time', 0.0)
    bob = 1 if (state == 'idle' and int(at*8)%2==0) else 0
    tilt = -2 if state == 'jump' and p.facing==1 else (2 if state=='jump' else 0)
    pygame.draw.rect(spr, (34, 176, 192), (2, 2+bob, p.w-4, p.h-4))
    pygame.draw.rect(spr, (79, 227, 247), (3, 3+bob, p.w-6, p.h-10))
    pygame.draw.rect(spr, (255, 92, 92), (6, 8+bob, p.w - 12, 6))
    leg_idx = int(at*12)%6 if state=='run' else 0
    lx = 6
    rx = p.w-12
    ly = p.h-10
    if state=='run':
        phase = leg_idx%3
        pygame.draw.rect(spr, (40, 60, 96), (lx, ly + (2 if phase==0 else 0), 6, 10))
        pygame.draw.rect(spr, (40, 60, 96), (rx, ly + (2 if phase==1 else 0), 6, 10))
    else:
        pygame.draw.rect(spr, (40, 60, 96), (lx, ly, 6, 10))
        pygame.draw.rect(spr, (40, 60, 96), (rx, ly, 6, 10))
    gunx = p.w-8 if p.facing==1 else 2
    pygame.draw.rect(spr, (60, 68, 100), (gunx- (6 if p.facing==1 else 0), 14+bob, 12, 4))
    surf.blit(spr, (int(p.x - camx + tilt), int(p.y)))
    if hasattr(p, 'muzzle_time') and p.muzzle_time>0:
        mx = (p.x - camx + (p.w if p.facing==1 else -6))
        my = p.y + 16 + bob
        m = pygame.Surface((20, 12), pygame.SRCALPHA)
        pygame.draw.rect(m, (255,220,120,180), (0, 4, 20, 4))
        pygame.draw.rect(m, (255,240,160,140), (8, 2, 12, 2))
        surf.blit(m, (int(mx), int(my)))

def draw_enemy(surf, e, camx, ticks=0):
    sx = e.x - camx + e.w/2
    sy = e.y + e.h
    pygame.draw.ellipse(surf, (0,0,0,90), (sx-16, sy-5, 32, 10))
    spr = pygame.Surface((int(e.w), int(e.h)), pygame.SRCALPHA)
    pygame.draw.rect(spr, (12, 12, 20), (0, 0, e.w, e.h))
    at = getattr(e, 'anim_time', 0.0)
    state = getattr(e, 'anim_state', 'walk')
    bob = 1 if (state=='idle' and int(at*6)%2==0) else 0
    pygame.draw.rect(spr, (215, 150, 60), (2, 2+bob, e.w-4, e.h-4))
    pygame.draw.rect(spr, (247, 182, 79), (3, 3+bob, e.w-6, e.h-10))
    if state=='walk':
        idx = int(at*10)%4
        lx = 6
        rx = e.w-12
        ly = e.h-10
        pygame.draw.rect(spr, (170, 130, 50), (lx, ly + (2 if idx%2==0 else 0), 6, 10))
        pygame.draw.rect(spr, (170, 130, 50), (rx, ly + (2 if idx%2==1 else 0), 6, 10))
    surf.blit(spr, (int(e.x - camx), int(e.y)))

def draw_bullet(surf, b, camx):
    col = (156, 245, 79) if b.owner == 'player' else (255, 107, 107)
    pygame.draw.rect(surf, col, (b.x - camx, b.y, b.w, b.h))
    trail = (b.x - camx - (6 if b.vx>0 else -6), b.y+2, 6, 2)
    pygame.draw.rect(surf, (255,255,255,120), trail)
    glow = pygame.Surface((16, 16), pygame.SRCALPHA)
    pygame.draw.circle(glow, (col[0], col[1], col[2], 110), (8,8), 6)
    surf.blit(glow, (int(b.x - camx - 4), int(b.y - 4)))

def draw_hud(surf, WIDTH, HEIGHT, player, msg, game_over):
    panel = pygame.Surface((WIDTH, 40), pygame.SRCALPHA)
    panel.fill((16,20,36,160))
    pygame.draw.rect(panel, (58,64,107), (0,0,WIDTH,40), 2)
    surf.blit(panel, (0,0))
    font = pygame.font.SysFont('segoeui', 20, bold=True)
    top = font.render(f'Contra: Bharat Ops — Health: {max(0,int(player.hp))} — Score: {player.score}', True, (230,230,230))
    surf.blit(top, (16, 10))
    right = font.render(msg, True, (183,196,255))
    surf.blit(right, (WIDTH - right.get_width() - 16, 10))
    if game_over:
        o = pygame.font.SysFont('segoeui', 32, bold=True)
        t = o.render('Mission Failed — Press R to Restart', True, (230,230,230))
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0,0,0,140))
        surf.blit(overlay, (0,0))
        surf.blit(t, (WIDTH//2 - t.get_width()//2, HEIGHT//2 - t.get_height()//2))

def draw_postfx(surf, WIDTH, HEIGHT):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    for y in range(0, HEIGHT, 3):
        pygame.draw.line(overlay, (0,0,0,24), (0,y), (WIDTH,y))
    pygame.draw.rect(overlay, (0,0,0,40), (0,0,WIDTH,8))
    pygame.draw.rect(overlay, (0,0,0,40), (0,HEIGHT-8,WIDTH,8))
    pygame.draw.rect(overlay, (0,0,0,40), (0,0,8,HEIGHT))
    pygame.draw.rect(overlay, (0,0,0,40), (WIDTH-8,0,8,HEIGHT))
    surf.blit(overlay, (0,0))

def draw_splash(surf, WIDTH, HEIGHT):
    bg = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    for y in range(HEIGHT):
        t = y/HEIGHT
        r = int(18*(1-t)+11*t)
        g = int(24*(1-t)+14*t)
        b = int(42*(1-t)+26*t)
        pygame.draw.line(bg, (r,g,b), (0,y), (WIDTH,y))
    surf.blit(bg, (0,0))
    flagbar = pygame.Surface((WIDTH, 54), pygame.SRCALPHA)
    pygame.draw.rect(flagbar, (255, 153, 51), (0, 0, WIDTH, 18))
    pygame.draw.rect(flagbar, (255, 255, 255), (0, 18, WIDTH, 18))
    pygame.draw.rect(flagbar, (19, 136, 8), (0, 36, WIDTH, 18))
    cx = WIDTH//2
    cy = 27
    pygame.draw.circle(flagbar, (0, 56, 168), (cx, cy), 9, 2)
    for i in range(24):
        ang = i * (math.pi * 2 / 24)
        x2 = cx + math.cos(ang) * 9
        y2 = cy + math.sin(ang) * 9
        pygame.draw.line(flagbar, (0, 56, 168), (cx, cy), (x2, y2), 1)
    surf.blit(flagbar, (0,0))
    title_font = pygame.font.SysFont('segoeui', 56, bold=True)
    sub_font = pygame.font.SysFont('segoeui', 24, bold=True)
    title = title_font.render('barratEPIC', True, (235,240,255))
    sub = sub_font.render('made by ceaserzhao', True, (183,196,255))
    glow = pygame.Surface((title.get_width()+40, title.get_height()+40), pygame.SRCALPHA)
    pygame.draw.circle(glow, (30,40,80,80), (glow.get_width()//2, glow.get_height()//2), max(glow.get_width(), glow.get_height())//3)
    surf.blit(glow, (WIDTH//2 - glow.get_width()//2, HEIGHT//2 - glow.get_height()//2 - 20))
    surf.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//2 - title.get_height()//2 - 16))
    surf.blit(sub, (WIDTH//2 - sub.get_width()//2, HEIGHT//2 + 24))
    hint = sub_font.render('Press any key...', True, (160,170,210))
    surf.blit(hint, (WIDTH//2 - hint.get_width()//2, HEIGHT - 80))
