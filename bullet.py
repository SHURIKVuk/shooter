from sprite import *
from const import *
class Bullet(Sprite):
    def __init__(self, name, w, h, x, y, speed = 5):
        super().__init__(name, w, h, x, y)
        self.speed = speed

    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()