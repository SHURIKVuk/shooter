#создай игру "Лабиринт"!
from pygame import *
import time as t

from sprite import *
from player import *
from enemy import *
from rock import *
from shield import *

# создание окна размером 700 на 500
window = display.set_mode((WIN_W, WIN_H))
# создание таймера
clock = time.Clock()

# название окна
display.set_caption("Лабиринт")



mixer.init()
mixer.music.load('images/space.ogg')
mixer.music.set_volume(0.1)
mixer.music.play(-1)

hit = mixer.Sound('images/fire.ogg')

font.init()
my_font = font.SysFont('verdana', 30)

# задать картинку фона такого же размера, как размер окна
background = Sprite("images/galaxy.jpg", WIN_W, WIN_H, 0, 0)
hero = Player("images/rocket.png", 'images/rocketshield.png', ROCKET_W, ROCKET_H, 0, WIN_H - ROCKET_H, speed)
hero.rect.centerx = WIN_W // 2

rocks = sprite.Group()
for rock in range(METEORS):
    rock = Rock('images/asteroid.png', ROCK_S, ROCK_S, ROCKSX, ROCKSY)
    rocks.add(rock)

ufos = sprite.Group()
for i in range(UFOS):
    ufo = Enemy("images/ufo.png", UFO_W, UFO_H)
    ufos.add(ufo)

shield = Shield('images/shield.png', SHIELDS, SHIELDS)

gg = Sprite("images/game-over.jpg", WIN_W, WIN_H, 0, 0)
ggw = Sprite("images/win.jpg", WIN_W, WIN_H, 0, 0)



startt = t.time()
endt = t.time()

# игровой цикл
game = True
finish = False
while game:
    if not finish:
        startt = endt
        endt = t.time()
        delta = endt - startt


        skipped = my_font.render(f'Пропущено: {hero.skip}', True, WHITE)
        stopped = my_font.render(f'Побеждено: {hero.falens}', True, WHITE)

        # отобразить картинку фона
        background.draw(window)
        hero.draw(window)
        ufos.draw(window)
        hero.bullets.draw(window)
        rocks.draw(window)
        shield.draw(window)

        window.blit(skipped, (0, 0))
        window.blit(stopped, (0, 35))

        hero.go(K_a, K_d, delta)
        hero.has_shield()

        ufos.update(hero, delta)
        hero.bullets.update()
        rocks.update(delta)
        shield.spawn()
        shield.update(delta)

        if sprite.spritecollide(hero, ufos, True) or hero.skip > MAXSKIP:
            ufo = Enemy("images/ufo.png", UFO_W, UFO_H)
            ufos.add(ufo)
            if not hero.hassh:
                gg.draw(window)
                finish = True
        if sprite.spritecollide(hero, rocks, True):
            rock = Rock('images/asteroid.png', ROCK_S, ROCK_S, ROCKSX, ROCKSY)
            rocks.add(rock)
            if not hero.hassh:
                gg.draw(window)
                finish = True
        # if sprite.collide_mask(hero, walls):
        #     hit.play()
        #     hero.rect.x = sx1
        #     hero.rect.y = sy1
        if sprite.collide_rect(hero, shield):
            hero.hassh = True
            hero.lastsht = timer()
            shield.hide()

        if hero.falens >= TOWIN:
            ggw.draw(window)
            finish = True

        ufos_vs_bullets = sprite.groupcollide(ufos, hero.bullets, True, True)
        for cillide in ufos_vs_bullets:
            ufo = Enemy("images/ufo.png", UFO_W, UFO_H)
            ufos.add(ufo)
            hero.falens += 1

    # слушать события и обрабатывать
    for e in event.get():
        # выйти, если нажат "крестик"
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_r:
                hero.rect.centerx = WIN_W // 2
                hero.hassh = False
                shield.hide()
                for ufo in ufos:
                    ufo.reset()
                for bullet in hero.bullets:
                    bullet.kill()
                for rock in rocks:
                    rock.reset()
                hero.skip = 0
                hero.falens = 0
                finish = False
            if e.key == K_SPACE:
                if not finish:
                    hit.play()
                    hero.shoot()
    # обновить экран, чтобы отобрзить все изменения
    display.update()
    clock.tick(FPS)