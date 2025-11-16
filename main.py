import pygame
from random import randint
from sys import exit
import math

pygame.init()

display = pygame.display.set_mode((600, 600))
pygame.display.set_caption("ball busting")
clock = pygame.time.Clock()

class Ball:
    def __init__(self, x, y, radius, speed_x, speed_y):
        self.x = x
        self.y = y
        self.radius = radius
        self.speed_x = speed_x
        self.speed_y = speed_y

    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y

        if self.x + self.radius >= 600 or self.x - self.radius <= 0:
            self.speed_x *= -1
        if self.y + self.radius >= 600 or self.y - self.radius <= 0:
            self.speed_y *= -1

    def draw(self):
        pygame.draw.circle(display, (0,0,0), (int(self.x), int(self.y)), self.radius)

def randv(mi, ma):
    while True:
        v = randint(mi, ma)
        if v != 0:
            return v

def check_collision(ball1, ball2):
    dx = ball1.x - ball2.x
    dy = ball1.y - ball2.y
    distance = math.hypot(dx, dy)
    if distance < ball1.radius + ball2.radius:
        ball1.speed_x, ball2.speed_x = ball2.speed_x, ball1.speed_x
        ball1.speed_y, ball2.speed_y = ball2.speed_y, ball1.speed_y

balls = []
spawn_timer = 0
spawn_interval = 1000

balls.append(Ball(200,200,15,randv(-10,10),randv(-10,10)))

while True:
    dt = clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    spawn_timer += dt
    if spawn_timer >= spawn_interval:
        spawn_timer -= spawn_interval
        balls.append(Ball(
            randint(50, 550),
            randint(50, 550),
            15,
            randv(-5,5),
            randv(-5,5)
        ))

    for ball in balls:
        ball.move()

    for i in range(len(balls)):
        for j in range(i+1, len(balls)):
            check_collision(balls[i], balls[j])

    display.fill((255,255,255))

    for ball in balls:
        ball.draw()

    pygame.display.flip()
