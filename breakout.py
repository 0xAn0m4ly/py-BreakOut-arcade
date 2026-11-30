import pygame

window_wight = 900
window_height = 1300
racket_x = 400
racket_speed = 7
ball_x = 450
ball_y = 800
ball_speed = 2
ball_speed_x = 0

running = True
start = True
collision_1 = False
left_boundarie = False
right_boundarie = False

pygame.init()

window = pygame.display.set_mode((window_wight, window_height))
pygame.display.set_caption("Breakout")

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

    if start:
        ball_y += ball_speed

    if ball.colliderect(racket):
        start = False
        ball_y -= 15
        collision_point = ball.x - racket.x
        print(collision_point)
        if -34 <= collision_point < 16:
            ball_speed_x = -3
        elif 16 <= collision_point <= 50:
            ball_speed_x = 0
        elif 50 < collision_point <= 100:
            ball_speed_x = 3 
        collision_1 = True

    if ball_x <= 27:
        collision_1 = False
        left_boundarie = True
    elif ball_x >= 873:
        collision_1 = False
        right_boundarie = True

    if collision_1:
        ball_y -= ball_speed
        ball_x += ball_speed_x

    if left_boundarie:
        ball_y -= ball_speed
        ball_x += ball_speed

    if right_boundarie:
        ball_y -= ball_speed
        ball_x -= ball_speed


    if ball_y >= 1250:
        print('You loose')
        running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()