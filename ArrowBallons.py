import pygame, random, math, sys
pygame.init()
W, H = 1000, 700
screen = pygame.display.set_mode((W,H))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Consolas", 22)
class Ballon:
    def __init__(self):
        side = random.choice(["bottom","left", "right"])
        if side == "bottom":
            self.x = random.randint(80, W-80)
            self.y = H + 80
            self.vx = random.uniform(-0.5, 0.5)
            self.vy = random.uniform(1.0, 2.0)
        elif side == "left":
            self.x = -80
            self.y = random.randint(80, H-80)
            self.vx = random.uniform(1.0, 2.0)
            self.vy = random.uniform(-0.5, 0.5)
        else:
            self.x = W + 80
            self.y = random.randint(80, H-80)
            self.vx = random.uniform(1.0, 2.0)
            self.vy = random.uniform(-0.5, 0.5)
        self.w = random.randint(80, 120)
        self.h = int(self.w * 1.4)
        self.hidden_digits = [str(random.randint(0,9)) for _ in range(random.randint(40,80))]
    def update(self):
        self.x += self.vx
        self.y += self.vy
    def draw(self, s): 
        pygame.draw.ellipse(s, (0,180,0), (self.x-self.w//2, self.y-self.h//2, self.w, self.h), 2)
    def hit(self, arrows):
        bx1 = self.x - self.w//2
        by1 = self.y - self.h//2
        bx2 = bx1 + self.w
        by2 = by1 + self.h
        for a in arrows:
            if bx1 < a.x < bx2 and by1 < a.y < by2:
                a.dead = True
                self.alive = False
                return True
            return False
class Arrow:
    def __init__(self, target):
        start_side = random.choice(["bottom","left", "right"])
        if start_side == "bottom":
            self.x = random.randint(0, W)
            self.y = H + 40
        elif start_side == "left":
            self.x = -40
            self.y = random.randint(0, H)
        else:
            self.x = W + 40
            self.y = random.randint(0, H)
        angle = math.atan2(target.y - self.y, target.x - self.x)
        self.vx = math.cos(angle)*5
        self.vy = math.sin(angle)*5
        self.dead = False
    def update(self):
        self.x += self.vx
        self.y += self.vy
    def draw(self, s):
        pygame.draw.line(s, (255,255,255), (self.x, self.y), (self.x - self.vx*5, self.y - self.vy*5), 2)
class SprayDigit:
    def __init__(self, x, y, ch):
        self.x = x
        self.y = y
        angle = random.uniform(0, math.pi*2)
        speed = random.uniform(1, 4)
        self.vx = math.cos(angle)*speed
        self.vy = math.sin(angle)*speed - random.uniform(2,4)
        self.ch = ch
        self.life = random.randint(50,110)
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15
        self.life -= 1
    def draw(self, s):
        txt = font.render(self.ch, True, (0,255,0))
        s.blit(txt, (self.x, self.y))
ballons = []
arrows = []
spray = []
shoot_timer = 0
def spawn_ballon():
    ballons.append(Ballon())
SPAWN = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN, 900)
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if e.type == SPAWN:
            spawn_ballon()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                if ballons:
                    target = min(ballons, key = lambda b: abs(b.x - W//2) + abs(b.y - H//2))
                    arrows.append(Arrow(target))
    shoot_timer += 1
    if shoot_timer > 70 and ballons:
        shoot_timer = 0
        target = random.choice(ballons)
        arrows.append(Arrow(target))
    screen.fill((0,0,0))
    for b in ballons[:]:
        b.update()
        b.draw(screen)
        if b.hit(arrows):
            for ch in b.hidden_digits:
                spray.append(SprayDigit(b.x, b.y, ch))
            ballons.remove(b)
    for a in arrows[:]:
        a.update()
        a.draw(screen)
        if a.dead or a.x < -50 or a.x > W+50 or a.y < -50 or a.y > H+50:
            arrows.remove(a)
    for sp in spray[:]:
        sp.update()
        sp.draw(screen)
        if sp.life <= 0:
            spray.remove(sp)
    pygame.display.update()
    clock.tick(60)
