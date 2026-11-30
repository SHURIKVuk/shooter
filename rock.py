from sprite import *
from const import *
from random import choice, randint

class Rock(Sprite):
    def __init__(self, name, w, h, speedx = 1, speedy = 1):
        super().__init__(name, w, h, 0, 0)
        self.speedx = speedx
        self.speedy = speedy
        self.reset()

    def update(self, delta):
        self.rect.y += self.speedy * delta
        self.rect.x += self.speedx * delta
        if self.rect.centery > WIN_H:
            self.reset()
        if self.rect.centerx > WIN_W:
            self.rect.centerx = 0
        if self.rect.centerx < 0:
            self.rect.centerx = WIN_W

    def reset(self):
        self.rect.x = randint(0, WIN_W - self.rect.width)
        self.rect.y = randint(0, 100)
        self.speedx = self.speedx * choice((-1, 1))