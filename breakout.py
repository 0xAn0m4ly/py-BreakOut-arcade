import pygame

window_wight = 900
window_height = 1300
racket_x = 400
racket_speed = 7

running = True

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

    pygame.display.flip()
    clock.tick(60)

pygame.quit()