from sprite import *
from const import *
from random import choice, randint
from time import time as timer

class Shield(Sprite):
    def __init__(self, name, w, h, speed = SHIELDSPEED):
        super().__init__(name, w, h, -w, -h)
        self.speed = speed
        self.hide()

    def update(self, delta):
        if self.is_flying:
            self.rect.y += self.speed * delta
            if self.rect.bottom > WIN_H:
                self.is_flying = False
                self.lastftime = timer()
                self.hide()

    def spawn(self):
        if not self.is_flying:
            now = timer()
            if now - self.lastftime >= SHIELDSPAWNT:
                self.rect.x = randint(0, WIN_W - self.rect.width)
                self.rect.y = randint(0, 100)
                self.is_flying = True

    def hide(self):
        self.is_flying = False
        self.lastftime = timer()
        self.rect.x = -self.rect.width
        self.rect.y = -self.rect.height