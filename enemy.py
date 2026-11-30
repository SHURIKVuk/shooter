from sprite import *
from const import *
from random import choice, randint

class Enemy(Sprite):
    def __init__(self, name, w, h, speed = UFOSPEED):
        super().__init__(name, w, h, 0, 0)
        self.speed = speed
        self.reset()

    def update(self, player, delta):
        self.rect.y += self.speed * delta
        if self.rect.bottom > WIN_H:
            self.reset()
            player.skip += 1

    def reset(self):
        self.rect.x = randint(0, WIN_W - self.rect.width)
        self.rect.y = randint(0, 100)