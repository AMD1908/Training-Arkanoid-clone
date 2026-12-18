import pygame
from time import *
import os
import sys

if getattr(sys, 'frozen', False):
    os.chdir(sys._MEIPASS)

pygame.init()
pygame.mixer.init()
window = pygame.display.set_mode((500, 500))
col = (200, 200, 100)
window.fill(col)
clock = pygame.time.Clock()
RED = (255, 0, 0)
GREEN = (0, 255, 51)
BlUE = (0, 0, 255)
ORANGE = (255, 123, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
LIGHT_GREEN = (200, 255, 200)
LIGHT_RED = (250, 128, 114)
BLACK = (0, 0, 0)
DARK_BLUE = (0, 0, 100)
LIGHT_BLUE = (80, 80, 255)
speed_x = 3
speed_y = 3


class Area():
    def __init__(self, x=0, y=0, w=10, h=10, color=None):
        self.rect = pygame.Rect(x, y, w, h)
        self.fill_color = color

    def color(self, ncolor):
        self.fill_color = ncolor

    def fill(self):
        pygame.draw.rect(window, self.fill_color, self.rect)

    def collide_point(self, x, y):
        return self.rect.collidepoint(x, y)


class picture(Area):
    def __init__(self, file_name, x=0, y=0, w=10, h=10):
        Area.__init__(self, x=x, y=y, w=w, h=h, color=None)
        self.image = pygame.image.load(file_name)

    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

    def colliderect(self, rect):
        return self.rect.colliderect(rect)


class Label(Area):
    def set_text(self, text, fsize, color):
        self.image = pygame.font.SysFont('Arial', fsize).render(text, True, color)

    def draw(self, shift_x, shift_y):
        self.fill()
        window.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))
startx = 5
starty = 5

monsters = []
n = 9
for i in range(3):
    x = startx + (27 * i)
    y = starty + (55 * i)
    for k in range(n):
        monster = picture('enemy.png', x, y, 50, 50)
        monsters.append(monster)
        x += 55
    n -= 1
ball = picture('ball.png', 160, 200, 50, 50)
platform = picture('platform.png', 200, 330, 100, 30)
move_r = False
move_l = False
while True:
    window.fill(col)

    ball.draw()

    for i in monsters:
        i.draw()
        if i.rect.colliderect(ball.rect):
            monsters.remove(i)
            speed_y *= -1
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                move_r = True
            elif event.key == pygame.K_a:
                move_l = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_d:
                move_r = False
            elif event.key == pygame.K_a:
                move_l = False
    ball.rect.x += speed_x
    ball.rect.y += speed_y
    if ball.rect.x > 450 or ball.rect.x < 0:
        speed_x *= -1
    if ball.rect.y < 0:
        speed_y *= -1
    if move_r:
        platform.rect.x += 3
    if move_l:
        platform.rect.x -= 3
    if ball.colliderect(platform.rect):
        speed_y *= -1
    platform.draw()
    if len(monsters) == 0:
        win_text = Label(150, 150, 50, 50, col)
        win_text.set_text('YOU WIN!', 60, GREEN)
        window.fill(col)
        win_text.draw(10, 10)
        break

    if ball.rect.y > 350:
        defeat_text = Label(150, 150, 50, 50, col)
        defeat_text.set_text('YOU LOSE!', 60, RED)
        window.fill(col)
        defeat_text.draw(10, 10)
        break
    pygame.display.update()
    clock.tick(60)
pygame.mixer.music.stop()
pygame.display.update()


