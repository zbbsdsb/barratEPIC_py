import math
import time
import tkinter as tk
from src.entities import Player, Enemy, Bullet
from src.world import WIDTH, HEIGHT, LEVEL_W, GRAVITY, clamp, rect_collide, collide_entity, get_platforms
from src.visual_tk import draw_bg, draw_world, draw_hud

def run(smoketest=False, city='Mumbai'):
    root = tk.Tk()
    if smoketest:
        root.withdraw()
    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg='#0b0e1a', highlightthickness=0)
    canvas.pack()
    skip_splash = {'v': False}
    key = { 'left': False, 'right': False, 'up': False, 'shoot': False, 'restart': False }
    def kd(e):
        if e.keysym in ('Left','a'): key['left'] = True
        if e.keysym in ('Right','d'): key['right'] = True
        if e.keysym in ('Up','w'): key['up'] = True
        if e.keysym in ('space',): key['shoot'] = True
        if e.keysym in ('r',): key['restart'] = True
    def ku(e):
        if e.keysym in ('Left','a'): key['left'] = False
        if e.keysym in ('Right','d'): key['right'] = False
        if e.keysym in ('Up','w'): key['up'] = False
        if e.keysym in ('space',): key['shoot'] = False
        if e.keysym in ('r',): key['restart'] = False
    def any_input(_e=None):
        skip_splash['v'] = True
    root.bind('<KeyPress>', kd)
    root.bind('<KeyRelease>', ku)
    root.bind('<Button>', any_input)
    draw_bg(canvas, WIDTH, HEIGHT, LEVEL_W, 0, city)
    from src.visual_tk import draw_splash
    draw_splash(canvas, WIDTH, HEIGHT)
    canvas.update()
    start = time.time()
    while True:
        root.update_idletasks()
        root.update()
        if skip_splash['v']:
            break
        if smoketest and (time.time()-start) > 0.5:
            break
        if (time.time()-start) > 2.5:
            break
    player = Player()
    enemies = [Enemy(900, 200), Enemy(1800, 200), Enemy(2600, 200), Enemy(3600, 200)]
    bullets = []
    platforms = get_platforms(city)
    camera_x = 0
    game_over = False
    ticks = 0
    def step():
        nonlocal camera_x, bullets, game_over, ticks, player
        dt = 1/60
        dirx = (1 if key['right'] else 0) - (1 if key['left'] else 0)
        player.vx = dirx * player.speed
        if dirx != 0:
            player.facing = dirx
        if key['up'] and player.on_ground:
            player.vy = -player.jump
            player.on_ground = False
        player.vy += GRAVITY * dt
        if player.shoot_cd > 0:
            player.shoot_cd -= dt
        if key['shoot'] and player.shoot_cd <= 0 and not game_over:
            bx = player.x + (player.w if player.facing == 1 else -12)
            by = player.y + player.h * 0.45
            bullets.append(Bullet(bx, by, player.facing, 'player'))
            player.shoot_cd = 0.2
        if key['restart']:
            player = Player()
            for e in enemies:
                e.alive = True
                e.hp = 60
            bullets.clear()
            game_over = False
        collide_entity(player, dt, platforms)
        player.x += player.vx * dt
        player.y += player.vy * dt
        camera_x = clamp(player.x + player.w/2 - WIDTH/2, 0, LEVEL_W - WIDTH)
        for e in enemies:
            if not e.alive:
                continue
            if e.x <= e.pl:
                e.facing = 1
            if e.x >= e.pr:
                e.facing = -1
            e.vx = e.facing * e.speed * 0.5
            dist = abs((e.x + e.w/2) - (player.x + player.w/2))
            if e.shoot_cd > 0:
                e.shoot_cd -= dt
            if dist < 520 and abs(e.y - player.y) < 60 and e.shoot_cd <= 0:
                dirp = 1 if player.x > e.x else -1
                bx = e.x + (e.w if dirp == 1 else -12)
                by = e.y + e.h * 0.45
                bullets.append(Bullet(bx, by, dirp, 'enemy'))
                e.shoot_cd = 1.0
            e.vy += GRAVITY * dt
            collide_entity(e, dt, platforms)
            e.x += e.vx * dt
            e.y += e.vy * dt
        for b in bullets:
            if not b.alive:
                continue
            b.x += b.vx * dt
            b.y += b.vy * dt
            if b.x < 0 or b.x > LEVEL_W:
                b.alive = False
                continue
            hit_platform = False
            for px, py, pw, ph in platforms:
                bx, by, bw, bh = int(b.x), int(b.y), int(b.w), int(b.h)
                if rect_collide(bx, by, bw, bh, px, py, pw, ph):
                    hit_platform = True
                    break
            if hit_platform:
                b.alive = False
                continue
            if b.owner == 'player':
                for e in enemies:
                    ex, ey, ew, eh = e.rect()
                    if e.alive and rect_collide(int(b.x), int(b.y), int(b.w), int(b.h), ex, ey, ew, eh):
                        e.hp -= b.damage
                        b.alive = False
                        if e.hp <= 0:
                            e.alive = False
                            player.score += 100
                        break
            else:
                px, py, pw, ph = player.rect()
                if player.alive and rect_collide(int(b.x), int(b.y), int(b.w), int(b.h), px, py, pw, ph):
                    player.hp -= b.damage
                    b.alive = False
                    if player.hp <= 0:
                        player.alive = False
                        game_over = True
        bullets[:] = [b for b in bullets if b.alive]
        draw_bg(canvas, WIDTH, HEIGHT, LEVEL_W, camera_x, city)
        draw_world(canvas, platforms, enemies, bullets, player, camera_x)
        draw_hud(canvas, player, game_over, WIDTH, HEIGHT)
        canvas.update()
        ticks += 1
        if smoketest and ticks > 120:
            print('SMOKETEST_OK')
            root.destroy()
            return
        root.after(16, step)
    root.after(16, step)
    root.mainloop()
