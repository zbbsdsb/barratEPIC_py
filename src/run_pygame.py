import pygame
import math
from src.entities import Player, Enemy, Bullet, Particle, PopupText
from src.world import WIDTH, HEIGHT, LEVEL_W, GRAVITY, clamp, rect_collide, collide_entity, get_platforms
from src.visual_pygame import build_backgrounds, draw_india_bg, draw_platforms, draw_player, draw_enemy, draw_bullet, draw_hud, draw_postfx, draw_splash

def run(smoketest=False, city='Mumbai'):
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    splash_time = 0
    showing_splash = True
    while showing_splash:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                showing_splash = False
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                showing_splash = False
        screen.fill((11,14,26))
        draw_splash(screen, WIDTH, HEIGHT)
        pygame.display.flip()
        dt_s = min(clock.tick(60) / 1000.0, 0.033)
        splash_time += dt_s
        if smoketest and splash_time > 0.5:
            showing_splash = False
        elif splash_time > 2.5:
            showing_splash = False
    player = Player()
    enemies = [Enemy(900, 200), Enemy(1800, 200), Enemy(2600, 200), Enemy(3600, 200)]
    bullets = []
    particles = []
    popups = []
    camera_x = 0
    game_over = False
    msg = 'Arrow/WASD move, W/Up jump, Space shoot'
    shoot_pressed = False
    ticks = 0
    platforms = get_platforms(city)
    sky, skyline, flagbar = build_backgrounds(WIDTH, HEIGHT, LEVEL_W, city)
    shake = 0.0
    running = True
    while running:
        dt = min(clock.tick(60) / 1000.0, 0.033)
        if shake > 0:
            shake = max(0.0, shake - dt * 24)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_r:
                    player = Player()
                    for e in enemies:
                        e.alive = True
                        e.hp = 60
                    bullets.clear()
                    particles.clear()
                    popups.clear()
                    game_over = False
                if event.key == pygame.K_SPACE:
                    shoot_pressed = True
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_SPACE:
                    shoot_pressed = False
        keys = pygame.key.get_pressed()
        left = keys[pygame.K_LEFT] or keys[pygame.K_a]
        right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
        up = keys[pygame.K_UP] or keys[pygame.K_w]
        dirx = (1 if right else 0) - (1 if left else 0)
        player.vx = dirx * player.speed
        if dirx != 0:
            player.facing = dirx
        if up and player.on_ground:
            player.vy = -player.jump
            player.on_ground = False
        player.vy += GRAVITY * dt
        if player.shoot_cd > 0:
            player.shoot_cd -= dt
        if shoot_pressed and player.shoot_cd <= 0 and not game_over:
            bx = player.x + (player.w if player.facing == 1 else -12)
            by = player.y + player.h * 0.45
            bullets.append(Bullet(bx, by, player.facing, 'player'))
            for i in range(6):
                particles.append(Particle(bx, by, player.facing* (400+60*i), -40+i*10, 0.15, (255,220,120), 3))
            player.shoot_cd = 0.2
            player.muzzle_time = 0.12
        if player.muzzle_time > 0:
            player.muzzle_time -= dt
        collide_entity(player, dt, platforms)
        player.x += player.vx * dt
        player.y += player.vy * dt
        camera_x = clamp(player.x + player.w/2 - WIDTH/2, 0, LEVEL_W - WIDTH)
        prev_state = player.anim_state
        if not player.on_ground:
            player.anim_state = 'jump'
        elif abs(player.vx) > 1:
            player.anim_state = 'run'
        else:
            player.anim_state = 'idle'
        player.anim_time = 0.0 if player.anim_state != prev_state else (player.anim_time + dt)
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
            prev_e = e.anim_state
            if abs(e.vx) > 1 and hasattr(e, 'on_ground') and e.on_ground:
                e.anim_state = 'walk'
            else:
                e.anim_state = 'idle'
            e.anim_time = 0.0 if e.anim_state != prev_e else (e.anim_time + dt)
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
                bx, by, bw, bh = b.rect()
                if rect_collide(bx, by, bw, bh, px, py, pw, ph):
                    hit_platform = True
                    break
            if hit_platform:
                b.alive = False
                for i in range(5):
                    particles.append(Particle(b.x, b.y, (-120+i*60)*(1 if b.vx>0 else -1), -80+i*30, 0.25, (255,200,100) if b.owner=='player' else (255,120,120), 3))
                shake = max(shake, 6)
                continue
            if b.owner == 'player':
                for e in enemies:
                    bx, by, bw, bh = b.rect()
                    ex, ey, ew, eh = e.rect()
                    if e.alive and rect_collide(bx, by, bw, bh, ex, ey, ew, eh):
                        e.hp -= b.damage
                        b.alive = False
                        if e.hp <= 0:
                            e.alive = False
                            player.score += 100
                            for i in range(24):
                                particles.append(Particle(e.x, e.y, math.cos(i/24*math.pi*2)*220, math.sin(i/24*math.pi*2)*220, 0.6, (255,180,80), 4))
                            popups.append(PopupText(e.x, e.y-20, '+100', (255, 215, 0), 0.8))
                            shake = max(shake, 8)
                        break
            else:
                bx, by, bw, bh = b.rect()
                px, py, pw, ph = player.rect()
                if player.alive and rect_collide(bx, by, bw, bh, px, py, pw, ph):
                    player.hp -= b.damage
                    b.alive = False
                    if player.hp <= 0:
                        player.alive = False
                        game_over = True
        bullets = [b for b in bullets if b.alive]
        screen.fill((11, 14, 26))
        camx = camera_x + (math.sin(ticks*0.35)*shake if shake>0 else 0)
        draw_india_bg(screen, camx, sky, skyline, flagbar)
        draw_platforms(screen, camx, platforms)
        for e in enemies:
            if e.alive:
                draw_enemy(screen, e, camx, ticks)
        for b in bullets:
            draw_bullet(screen, b, camx)
        for p in list(particles):
            p.life -= dt
            p.x += p.vx * dt
            p.y += p.vy * dt
            if p.life <= 0:
                particles.remove(p)
                continue
            pygame.draw.circle(screen, p.color, (int(p.x - camx), int(p.y)), p.size)
        for t in list(popups):
            t.life -= dt
            t.y -= 40*dt
            if t.life <= 0:
                popups.remove(t)
                continue
            f = pygame.font.SysFont('segoeui', 22, bold=True)
            s = f.render(t.text, True, t.color)
            screen.blit(s, (int(t.x - camx), int(t.y)))
        draw_player(screen, player, camx, ticks)
        draw_hud(screen, WIDTH, HEIGHT, player, msg, game_over)
        draw_postfx(screen, WIDTH, HEIGHT)
        pygame.display.flip()
        ticks += 1
        if smoketest and ticks > 120:
            print('SMOKETEST_OK')
            running = False
