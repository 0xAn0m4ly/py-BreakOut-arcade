import pygame
import random

window_wight = 900
window_height = 1300
racket_x = 400
racket_speed = 7
ball_x = 450
ball_y = 800
ball_speed = 5
ball_speed_x = 0

running = True
start = True
collision_1 = False
left_boundarie = False
right_boundarie = False
block_collision = False
front_coming = False

pygame.init()

window = pygame.display.set_mode((window_wight, window_height))
pygame.display.set_caption("Breakout")

class Blocks(pygame.sprite.Sprite):
    def __init__(self, x, y, color):
        super().__init__()
        self.image = pygame.Surface((100,30))
        self.image.fill((color))
        self.rect = self.image.get_rect(topleft=(x,y))



blocks = pygame.sprite.Group()

for raw in range(6):
    for column in range(8):
        x = 30 + column * 105
        y = 175 + raw * 35
        if raw == 0:
            color = (255,89,94)
        elif raw == 1:
            color = (255,146,76)
        elif raw == 2:
            color = (255,202,58)
        elif raw == 3:
            color = (138,201,38)
        elif raw == 4:
            color = (0,212,255)
        elif raw == 5:
            color = (181,101,255)
        elif raw == 6:
            color = (241,91,181)
        new_block = Blocks(x,y,color)
        blocks.add(new_block)

clock = pygame.time.Clock()

while running:

    window.fill((0,0,70))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        if racket_x > 50:
            racket_x -= racket_speed
    elif keys[ pygame.K_RIGHT ] or keys[pygame.K_d]:
            if racket_x < 750:
                racket_x += racket_speed


    racket = pygame.draw.rect(window, (255,165,0), (racket_x,1150,100,25))
    ball = pygame.draw.circle(window, (127,255,212), radius=17, center=(ball_x,ball_y))
    blocks.draw(window)

    if start:
        ball_y += ball_speed

    if ball.colliderect(racket):
        start = False
        block_collision = False
        front_coming = False
        ball_y -= 15
        collision_point = ball.x - racket.x
        if -34 <= collision_point < 16:
            ball_speed_x = -3
        elif 16 <= collision_point <= 50:
            ball_speed_x = 0
        elif 50 < collision_point <= 100:
            ball_speed_x = 3 
        collision_1 = True

    if ball_x <= 27:
        collision_1 = False
        block_collision = False
        left_boundarie = True
    elif ball_x >= 873:
        collision_1 = False
        block_collision = False
        right_boundarie = True

    for block in blocks:
        if ball.colliderect(block):
            block.kill()
            block_collision = True
            front_coming = True
            number = random.randrange(3)
            break
    
    if collision_1:
        ball_y -= ball_speed
        ball_x += ball_speed_x

    if left_boundarie:
        if not front_coming:
            ball_y -= ball_speed
            ball_x += ball_speed
        else:
            ball_y += ball_speed
            ball_x += ball_speed

    if right_boundarie:
        if not front_coming:
            ball_y -= ball_speed
            ball_x -= ball_speed
        else:
            ball_y += ball_speed
            ball_x -= ball_speed

    if block_collision:
        collision_1 = False
        left_boundarie = False
        right_boundarie = False
        ball_speed_x = 0
        if number == 0:
            ball_x -= 3
            ball_y += ball_speed
        elif number == 1:
            ball_x += 0
            ball_y += ball_speed
        elif number == 2:
            ball_x += 3
            ball_y += ball_speed
            


    if ball_y >= 1250:
        print('You loose')
        running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()