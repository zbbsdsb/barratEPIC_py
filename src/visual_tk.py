import math

def draw_bg(canvas, WIDTH, HEIGHT, LEVEL_W, camera_x, city):
    canvas.delete('bg')
    for y in range(0, HEIGHT, 2):
        t = y/HEIGHT
        r = int(26*(1-t)+11*t)
        g = int(32*(1-t)+14*t)
        b = int(58*(1-t)+26*t)
        canvas.create_rectangle(0,y,WIDTH,y+2,fill=f'#{r:02x}{g:02x}{b:02x}',outline='',tag='bg')
    canvas.create_rectangle(0,0,WIDTH,18,fill='#ff9933',outline='',tag='bg')
    canvas.create_rectangle(0,18,WIDTH,36,fill='#ffffff',outline='',tag='bg')
    canvas.create_rectangle(0,36,WIDTH,54,fill='#138808',outline='',tag='bg')
    cx = WIDTH//2
    cy = 27
    canvas.create_oval(cx-9,cy-9,cx+9,cy+9,outline='#0038a8',width=2,tag='bg')
    for i in range(24):
        ang = i * (math.pi * 2 / 24)
        x2 = cx + math.cos(ang) * 9
        y2 = cy + math.sin(ang) * 9
        canvas.create_line(cx,cy,x2,y2,fill='#0038a8',width=1,tag='bg')
    for i in range(0, LEVEL_W, 320):
        h = 150 + math.sin(i * 0.004) * 30
        canvas.create_rectangle(i - camera_x*0.25, HEIGHT - h - 120, i - camera_x*0.25 + 260, HEIGHT - 120, fill='#111626',outline='',tag='bg')
    basey = HEIGHT - 220
    if city == 'Mumbai':
        gx = 1400 - camera_x*0.25
        canvas.create_rectangle(gx - 80, basey - 110, gx + 80, basey, fill='#c8b495',outline='',tag='bg')
        canvas.create_rectangle(gx - 40, basey - 70, gx + 40, basey, fill='#aa9678',outline='',tag='bg')
    elif city == 'NewDelhi':
        dx = 1400 - camera_x*0.25
        canvas.create_rectangle(dx - 60, basey - 100, dx + 60, basey, fill='#c8b495',outline='',tag='bg')
        canvas.create_rectangle(dx - 30, basey - 60, dx + 30, basey, fill='#aa9678',outline='',tag='bg')
    elif city == 'Varanasi':
        vx = 1400 - camera_x*0.25
        canvas.create_rectangle(vx - 140, basey - 140, vx + 140, basey, fill='#d4be8c', outline='', tag='bg')
        canvas.create_rectangle(vx - 40, basey - 80, vx + 40, basey, fill='#bda67a', outline='', tag='bg')
    elif city == 'Hyderabad':
        hx = 1400 - camera_x*0.25
        canvas.create_rectangle(hx - 80, basey - 120, hx + 80, basey, fill='#dec9a6', outline='', tag='bg')
        canvas.create_rectangle(hx - 20, basey - 160, hx + 20, basey - 120, fill='#cdb791', outline='', tag='bg')
        canvas.create_rectangle(hx - 80, basey - 160, hx - 40, basey - 120, fill='#cdb791', outline='', tag='bg')
        canvas.create_rectangle(hx + 40, basey - 160, hx + 80, basey - 120, fill='#cdb791', outline='', tag='bg')
    elif city == 'Chennai':
        cxm = 1400 - camera_x*0.25
        canvas.create_rectangle(cxm - 40, basey - 180, cxm + 40, basey, fill='#c0c8e0', outline='', tag='bg')
    elif city == 'Bangalore':
        bx = 1400 - camera_x*0.25
        canvas.create_rectangle(bx - 160, basey - 140, bx + 160, basey, fill='#d6d6c0', outline='', tag='bg')
        canvas.create_rectangle(bx - 60, basey - 180, bx + 60, basey - 140, fill='#c7c7af', outline='', tag='bg')
    elif city == 'Kolkata':
        kx = 1400 - camera_x*0.25
        for i in range(-4, 5):
            ih = 100 + abs(i)*10
            canvas.create_rectangle(kx + i*60, basey - ih, kx + i*60 + 40, basey, fill='#e0e0e0', outline='', tag='bg')
    elif city == 'Punjab':
        px = 1400 - camera_x*0.25
        canvas.create_rectangle(px - 120, basey - 120, px + 120, basey, fill='#e6e6c8', outline='', tag='bg')
        canvas.create_oval(px - 24, basey - 164, px + 24, basey - 116, fill='#e6e6c8', outline='', tag='bg')

def draw_splash(canvas, WIDTH, HEIGHT):
    canvas.delete('all')
    for y in range(0, HEIGHT, 2):
        t = y/HEIGHT
        r = int(18*(1-t)+11*t)
        g = int(24*(1-t)+14*t)
        b = int(42*(1-t)+26*t)
        canvas.create_rectangle(0,y,WIDTH,y+2,fill=f'#{r:02x}{g:02x}{b:02x}',outline='')
    canvas.create_rectangle(0,0,WIDTH,18,fill='#ff9933',outline='')
    canvas.create_rectangle(0,18,WIDTH,36,fill='#ffffff',outline='')
    canvas.create_rectangle(0,36,WIDTH,54,fill='#138808',outline='')
    cx = WIDTH//2
    cy = 27
    canvas.create_oval(cx-9,cy-9,cx+9,cy+9,outline='#0038a8',width=2)
    for i in range(24):
        ang = i * (math.pi * 2 / 24)
        x2 = cx + math.cos(ang) * 9
        y2 = cy + math.sin(ang) * 9
        canvas.create_line(cx,cy,x2,y2,fill='#0038a8',width=1)
    canvas.create_text(WIDTH//2, HEIGHT//2 - 12, text='barratEPIC', fill='#eef2ff', font=('Segoe UI', 40, 'bold'))
    canvas.create_text(WIDTH//2, HEIGHT//2 + 32, text='made by ceaserzhao', fill='#b7c4ff', font=('Segoe UI', 18, 'bold'))
    canvas.create_text(WIDTH//2, HEIGHT - 60, text='Press any key...', fill='#aab4e6', font=('Segoe UI', 14, 'bold'))

def draw_world(canvas, platforms, enemies, bullets, player, camera_x):
    canvas.delete('world')
    for px, py, pw, ph in platforms:
        canvas.create_rectangle(px - camera_x, py, px - camera_x + pw, py + ph, fill='#2a314f',outline='',tag='world')
        canvas.create_rectangle(px - camera_x, py, px - camera_x + pw, py + 6, fill='#404a70',outline='',tag='world')
        for i in range(px - camera_x, px - camera_x + pw, 32):
            canvas.create_rectangle(i, py + 10, i + 20, py + 16, fill='#242a44',outline='',tag='world')
    for e in enemies:
        if e.alive:
            cx = e.x - camera_x + e.w/2
            cy = e.y + e.h
            canvas.create_oval(cx-16, cy-5, cx+16, cy+5, fill='#000000',outline='',stipple='gray50',tag='world')
            canvas.create_rectangle(e.x - camera_x, e.y, e.x - camera_x + e.w, e.y + e.h, fill='#d7963c',outline='',tag='world')
            canvas.create_rectangle(e.x - camera_x+2, e.y+2, e.x - camera_x + e.w-2, e.y + e.h-2, fill='#f7b64f',outline='',tag='world')
    for b in bullets:
        col = '#9cf54f' if b.owner == 'player' else '#ff6b6b'
        canvas.create_rectangle(b.x - camera_x, b.y, b.x - camera_x + b.w, b.y + b.h, fill=col,outline='',tag='world')
        if b.vx:
            canvas.create_rectangle(b.x - camera_x - (6 if b.vx>0 else -6), b.y+2, b.x - camera_x - (0 if b.vx>0 else -12), b.y+4, fill='#ffffff',outline='',stipple='gray25',tag='world')
    canvas.create_rectangle(player.x - camera_x, player.y, player.x - camera_x + player.w, player.y + player.h, fill='#4fe3f7',outline='',tag='world')
    canvas.create_rectangle(player.x - camera_x + 6, player.y + 8, player.x - camera_x + player.w - 6, player.y + 14, fill='#ff5c5c',outline='',tag='world')

def draw_hud(canvas, player, game_over, WIDTH, HEIGHT):
    canvas.delete('hud')
    txt = f'Contra: Bharat Ops — Health: {max(0,int(player.hp))} — Score: {player.score}'
    canvas.create_text(10, 10, anchor='nw', text=txt, fill='#e6e6e6', font=('Segoe UI', 14, 'bold'), tag='hud')
    msg = 'Arrow/WASD move, W/Up jump, Space shoot'
    w = canvas.create_text(0,0,text=msg,fill='#b7c4ff',font=('Segoe UI', 14, 'bold'),tag='hud')
    bbox = canvas.bbox(w)
    canvas.coords(w, WIDTH - (bbox[2]-bbox[0]) - 10, 10)
    if game_over:
        canvas.create_rectangle(0,0,WIDTH,HEIGHT,fill='#000000',stipple='gray50',tag='hud')
        canvas.create_text(WIDTH//2, HEIGHT//2, text='Mission Failed — Press R to Restart', fill='#e6e6e6', font=('Segoe UI', 24, 'bold'), tag='hud')
