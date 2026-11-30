from pygame import *

class Sprite(sprite.Sprite):
    def __init__(self, name, w, h, x, y):
        super().__init__()
        self.image = transform.scale(
            image.load(name),
            # здесь - размеры картинки
            (w, h)
        )
        self.ileft = transform.flip(self.image, True, False)
        self.iright = self.image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def draw(self, window):
        window.blit(self.image,(self.rect.x, self.rect.y))