from sprite import *
from const import *
from bullet import *

from time import time as timer
class Player(Sprite):
    def __init__(self, name, name2, w, h, x, y, speed = 5, slow_speed = 200):
        super().__init__(name, w, h, x, y)
        self.speed = speed
        self.slow_speed = slow_speed
        self.fast_speed = speed
        self.bullets = sprite.Group()
        self.skip = 0
        self.falens = 0
        self.shielded = transform.scale(image.load(name2), (w, h))
        self.hassh = False
        self.lastsht = timer()

    def go(self, left, right, delta):
        if self.hassh:
            self.image = self.shielded
        else:
            self.image = self.iright
            
        keys_pressed = key.get_pressed()
        if keys_pressed[left] and self.rect.x >= 0:
            self.rect.x -= self.speed * delta
        if keys_pressed[right] and self.rect.x < WIN_W - ssize:
            self.rect.x += self.speed * delta
        
        if keys_pressed[K_LSHIFT]:
            self.speed = self.slow_speed
        else:
            self.speed = self.fast_speed

    def shoot(self):
        bullet = Bullet('images/bullet.png', BULLET_W, BULLET_H, self.rect.centerx, self.rect.y)
        self.bullets.add(bullet)

    def has_shield(self):
        if self.hassh:
            now = timer()
            if now - self.lastsht > SHIELD_HAVET:
                self.hassh = False