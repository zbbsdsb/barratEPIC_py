class Entity:
    def __init__(self, x, y, w, h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.vx = 0
        self.vy = 0
        self.alive = True
        self.facing = 1
    def rect(self):
        return (int(self.x), int(self.y), int(self.w), int(self.h))

class Player(Entity):
    def __init__(self):
        super().__init__(80, 200, 36, 48)
        self.speed = 520
        self.jump = 980
        self.hp = 100
        self.score = 0
        self.shoot_cd = 0
        self.on_ground = False
        self.anim_state = 'idle'
        self.anim_time = 0.0
        self.anim_frame = 0
        self.muzzle_time = 0.0

class Enemy(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, 34, 46)
        self.speed = 280
        self.hp = 60
        self.shoot_cd = 0
        self.pl = x - 100
        self.pr = x + 100
        self.on_ground = False
        self.anim_state = 'walk'
        self.anim_time = 0.0
        self.anim_frame = 0

class Bullet(Entity):
    def __init__(self, x, y, dir_, owner):
        super().__init__(x, y, 12, 6)
        self.vx = dir_ * 980
        self.vy = 0
        self.owner = owner
        self.damage = 25

class Particle:
    def __init__(self, x, y, vx, vy, life, color, size):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.life = life
        self.color = color
        self.size = size

class PopupText:
    def __init__(self, x, y, text, color, life):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.life = life
