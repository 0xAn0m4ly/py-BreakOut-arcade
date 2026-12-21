"""
Game Name: BreakOut
Description: This is my version of the
famous game Breakout, the machanics are the
same but the gameplay and the score
system have been redesigned. The game's goal
is to get the highest score possible while
the ball moves faster in each second!
Blocks have different health values and points.
Author: 0xAn0m4ly
Date: 21/12/2026
Version: 1.0
"""

#Libraries
import pygame
import random

#Game_settings
window_wight = 900
window_height = 1300
racket_x = 400
racket_speed = 7
ball_x = 450
ball_y = 800
ball_speed = 5
ball_speed_x = 0
level = 1
score = 0
top_score = 0

#Game_modes
running = True
welcome_page = True
start = True
game_over = False
new_level = False
collision_1 = False
left_boundarie = False
right_boundarie = False
block_collision = False
wall_collision = False
front_coming = False
level1_passed = False

pygame.init()

#Fonts
font_1 = pygame.font.SysFont("couriernew", 40)
font_2 = pygame.font.SysFont("impact", 125)
font_3 = pygame.font.SysFont("couriernew", 100)
font_4 = pygame.font.SysFont("ubuntumono", 45)
font_5 = pygame.font.SysFont("impact", 100)

#Sounds
sound_1 = pygame.mixer.Sound("sound_a.wav")
sound_2 = pygame.mixer.Sound("sound_b.wav")
sound_3 = pygame.mixer.Sound("game_over.wav")

#Window_settings
window = pygame.display.set_mode((window_wight, window_height))
pygame.display.set_caption("BreakOut")

#Blocks
class Blocks(pygame.sprite.Sprite):
    def __init__(self, x, y, color, hp, points):
        super().__init__()
        self.image = pygame.Surface((100,30))
        self.image.fill((color))
        self.rect = self.image.get_rect(topleft=(x,y))
        self.hp = hp
        self.points = points

class Blocks2(pygame.sprite.Sprite):
    def __init__(self, x, y, color):
        super().__init__()
        self.image = pygame.Surface((100,30))
        self.image.fill((color))
        self.rect = self.image.get_rect(topleft=(x,y))

blocks = pygame.sprite.Group()
blocks2 = pygame.sprite.Group()

def generate_blocks():
    for raw in range(6):
        for column in range(8):
            x = 30 + column * 105
            y = 175 + raw * 35
            if raw == 0:
                color = (255,89,94)
                hp = 1
                points = 5
            elif raw == 1:
                color = (255,146,76)
                hp = 2
                points = 10
            elif raw == 2:
                color = (255,202,58)
                hp = 3
                points = 15
            elif raw == 3:
                color = (138,201,38)
                hp = 2
                points = 10
            elif raw == 4:
                color = (0,212,255)
                hp = 2
                points = 10
            elif raw == 5:
                color = (181,101,255)
                hp = 1
                points = 5
            new_block = Blocks(x,y,color,hp, points)
            blocks.add(new_block)

def generate_blocks2():
    for raw in range(10):
        for column in range(8):
            x = 30 + column * 105
            y = 30 + raw * 35
            if raw == 0 or raw == 6:
                color = (255,89,94)
            elif raw == 1 or raw == 7:
                color = (255,146,76)
            elif raw == 2 or raw == 8:
                color = (255,202,58)
            elif raw == 3 or raw == 9:
                color = (138,201,38)
            elif raw == 4 or raw == 10:
                color = (0,212,255)
            elif raw == 5:
                color = (181,101,255)
            new_block = Blocks2(x,y,color)
            blocks2.add(new_block)

generate_blocks()
generate_blocks2()

clock = pygame.time.Clock()

#Events
increase_ball_speed = pygame.USEREVENT + 1
pygame.time.set_timer(increase_ball_speed, 2000)
increase_racket_speed = pygame.USEREVENT + 2
pygame.time.set_timer(increase_racket_speed, 6000)

#Game_loop
while running:

    window.fill((0,0,70))
    
    #Phrases
    score_phrase = font_1.render("Score", True, (255,255,255))
    score_number = font_1.render(str(score), True, (255,255,255))
    level_phrase = font_1.render("Level", True, (255,255,255))
    level_number = font_1.render(str(level), True, (255,255,255))
    button_phrase = font_5.render("Break!", True, (255,230,0))
    button_phrase_2 = font_2.render("Break!", True, (255,230,0))
    game_over_phrase = font_3.render("GameOver", True, (255,0,0))
    score_phrase_2 = font_4.render("Your score", True, (255,255,255))
    score_number_2 = font_4.render(str(score), True, (255,255,255))
    record_phrase = font_4.render("Top score", True, (255,255,255))
    record_number = font_4.render(str(top_score), True, (255,255,255))
    game_title = font_3.render("Breakout", True, (255,255,255))
    author = font_4.render("by OxAn0m4ly", True, (255,255,255))

    if welcome_page:
        button = pygame.draw.rect(window, (0,210,220), (275,870,350,150), border_radius=15)
        blocks2.draw(window)

        #Welcome page phrases
        window.blit(button_phrase_2, (316,910))
        window.blit(game_title, (210,500))
        window.blit(author, (350,610))

        pos_mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if button.collidepoint(pos_mouse):
                    for block in blocks2:
                        block.kill()
                        start = True
                        welcome_page = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    for block in blocks2:
                        block.kill()
                    start = True
                    welcome_page = False

    elif game_over:
        button = pygame.draw.rect(window, (0,210,220), (310,880,280,120), border_radius=15)

        #GameOver_phrases
        window.blit(button_phrase, (347,910))
        window.blit(game_over_phrase, (213,300))
        window.blit(score_phrase_2, (326,450))
        if score < 10:
            window.blit(score_number_2, (435,500))
        elif 10 <= score < 100:
            window.blit(score_number_2, (425,500))
        elif score > 100:
            window.blit(score_number_2, (415,500))
        window.blit(record_phrase, (337,580))
        if top_score < 10:
            window.blit(record_number, (437,635))
        elif 10 <= top_score < 100:
            window.blit(record_number, (427,635))
        elif top_score > 100:
            window.blit(record_number, (417,635))

        pos_mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if button.collidepoint(pos_mouse):
                    racket_x = 400
                    racket_speed = 7
                    ball_x = 450
                    ball_y = 800
                    ball_speed = 5
                    ball_speed_x = 0
                    level = 1
                    score = 0
                    for block in blocks:
                        block.kill()
                    generate_blocks()
                    level_2 = False
                    collision_1 = False
                    left_boundarie = False
                    right_boundarie = False
                    block_collision = False
                    wall_collision = False
                    front_coming = False
                    start = True
                    game_over = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    racket_x = 400
                    racket_speed = 7
                    ball_x = 450
                    ball_y = 800
                    ball_speed = 5
                    ball_speed_x = 0
                    level = 1
                    score = 0
                    for block in blocks:
                        block.kill()
                    generate_blocks()
                    level_2 = False
                    collision_1 = False
                    left_boundarie = False
                    right_boundarie = False
                    block_collision = False
                    wall_collision = False
                    front_coming = False
                    start = True
                    game_over = False
        

    elif not game_over and not welcome_page:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == increase_ball_speed:
                if ball_speed < 25:
                    ball_speed += 0.5
                else:
                    ball_speed += 0
            elif event.type == increase_racket_speed:
                if racket_speed < 11:
                    racket_speed += 1
                else:
                    racket_speed += 0

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            if racket_x > 50:
                racket_x -= racket_speed
        elif keys[ pygame.K_RIGHT ] or keys[pygame.K_d]:
                if racket_x < 750:
                    racket_x += racket_speed


        racket = pygame.draw.rect(window, (255,165,0), (racket_x,1150,100,25))
        ball = pygame.draw.circle(window, (127,255,212), radius=17, center=(ball_x,ball_y))
        front_wall = pygame.draw.rect(window, (255,165,0), (0,125,1300,25))
        blocks.draw(window)

        if start:
            ball_y += ball_speed

        if new_level:
            level += 1
            generate_blocks()
            new_level = False
            
        if ball.colliderect(racket):
            sound_1.play()
            start = False
            block_collision = False
            wall_collision = False
            front_coming = False
            ball_y -= 15
            ball_speed_x = 0
            collision_point = ball.x - racket.x
            if -34 <= collision_point < 26:
                ball_speed_x = -3
            elif 26 <= collision_point <= 40:
                ball_speed_x = 0
            elif 40 < collision_point <= 100:
                ball_speed_x = 3 
            collision_1 = True

        if ball_x <= 27:
            collision_1 = False
            block_collision = False
            wall_collision = False
            ball_speed_x = 0
            left_boundarie = True
        elif ball_x >= 873:
            collision_1 = False
            block_collision = False
            wall_collision = False
            ball_speed_x = 0
            right_boundarie = True

        for block in blocks:
            if ball.colliderect(block):
                sound_2.play()
                ball_y += 20
                block.hp -= 1
                if block.hp == 0:
                    block.kill()
                    score += block.points
                    if top_score < score:
                        top_score += block.points
                else:
                    block.image.fill((255,255,255))
                front_coming = True
                block_collision = True
                wall_collision = False
                collision_1 = False
                left_boundarie = False
                right_boundarie = False
                number = random.randrange(2)
                break

        if ball_y <= 185:
            wall_collision = True
            front_coming = True
            collision_1 = False
            left_boundarie = False
            right_boundarie = False
            number = random.randrange(2)
            

        if collision_1:
            ball_y -= ball_speed
            ball_x += ball_speed_x

        if left_boundarie:
            if not front_coming:
                ball_y -= ball_speed
                ball_x += 3
            else:
                ball_y += ball_speed
                ball_x += 3

        if right_boundarie:
            if not front_coming:
                ball_y -= ball_speed
                ball_x -= 3
            else:
                ball_y += ball_speed
                ball_x -= 3

        if block_collision:
            ball_speed_x = 0
            if number == 0:
                ball_x -= 3
                ball_y += ball_speed
            elif number == 1:
                ball_x += 3
                ball_y += ball_speed

        if wall_collision:
            ball_speed_x = 0
            if number == 0:
                ball_x -= 3
                ball_y += ball_speed
            elif number == 1:
                ball_x += 3
                ball_y += ball_speed
        
        if len(blocks) == 0:
            print("level_2")
            new_level = True

        if ball_y >= 1250:
            sound_3.play()
            game_over = True

        window.blit(score_phrase, (200,18))
        if score < 10:
            window.blit(score_number, (250,59))
        elif 10 <= score < 100:
            window.blit(score_number, (240,59))
        elif 100 <= score < 1000:
            window.blit(score_number, (230,59))
        else:
            window.blit(score_number, (220,59))
        window.blit(level_phrase, (550,18))
        if level < 10:
            window.blit(level_number, (600,59))
        else: 
            window.blit(level_number, (590,59))


    pygame.display.flip()
    clock.tick(60)

pygame.quit()