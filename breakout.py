import pygame

window_wight = 900
window_height = 1300

running = True

pygame.init()

window = pygame.display.set_mode((window_wight, window_height))
pygame.display.set_caption("Breakout")

clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    window.fill((0,0,0))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()