import pygame
import time
import random

speed = 15

# window
win_x = 700
win_y = 500

# colors
black = pygame.Color(0, 0, 0)
white = pygame.Color(255, 255, 255)
red = pygame.Color(255, 0, 0)
green = pygame.Color(0, 255, 0)
blue = pygame.Color(0, 0, 255)

# initialize pygame
pygame.init()

# initialize window
pygame.display.set_caption("Snake")
game_window = pygame.display.set_mode((win_x, win_y))

# FPS
fps = pygame.time.Clock()

# default position
snake_pos = [100, 50]

# snake body
snake_body = [[100, 50],[90, 50], [80, 50], [70, 50]]

# fruit 
fruit_pos = [random.randrange(1, (win_x//10)) * 10, random.randrange(1, (win_y//10)) * 10]
fruit_spawn = True

# default direction
direction = 'RIGHT'
change_to = direction

# score
score = 0

# display score
def show_score(choice, color, font, size):
    # font 
    score_font = pygame.font.SysFont(font, size)
    # display surface
    score_surface = score_font.render('Score : ' + str(score), True, color)
    # object for score surface
    score_rect = score_surface.get_rect()
    # display score
    game_window.blit(score_surface, score_rect)

# game over
def game_over():
    go_font = pygame.font.SysFont('times new roman', 50)
    # surface
    go_surface = go_font.render('Score is : ' + str(score), True, red)
    # disp[ay surface
    go_rect = go_surface.get_rect()
    # position of text
    go_rect.midtop = (win_x/2, win_y/4)
    # blit text 
    game_window.blit(go_surface, go_rect)
    pygame.display.flip()
    # quit
    time.sleep(4)
    pygame.quit()
    quit()

# game funtion
while True:
    # key handling
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                change_to = 'UP'
            if event.key == pygame.K_DOWN:
                change_to = 'DOWN'
            if event.key == pygame.K_LEFT:
                change_to = 'LEFT'
            if event.key == pygame.K_RIGHT:
                change_to = 'RIGHT'
    # double key press handling
    if change_to == 'UP' and direction != 'DOWN':
        direction = 'UP'
    if change_to == 'DOWN' and direction != 'UP':
        direction = 'DOWN'
    if change_to == 'LEFT' and direction != 'RIGHT':
        direction = 'LEFT'
    if change_to == 'RIGHT' and direction != 'LEFT':
        direction = 'RIGHT'
    
    # move snake
    if direction == 'UP':
        snake_pos[1] -= 10
    if direction == 'DOWN':
        snake_pos[1] += 10
    if direction == 'LEFT':
        snake_pos[0] -= 10
    if direction == 'RIGHT':
        snake_pos[0] += 10

    # snake body grow
    snake_body.insert(0, list(snake_pos))
    if snake_pos[0] == fruit_pos[0] and snake_pos[1] == fruit_pos[1]:
        score += 10
        fruit_spawn = False
    else:
        snake_body.pop()

    if not fruit_spawn:
        fruit_pos = [random.randrange(1, (win_x//10)) * 10, random.randrange(1, (win_y//10)) * 10]

    fruit_spawn = True
    game_window .fill(black)

    for pos in snake_body:
        pygame.draw.rect(game_window, green, pygame.Rect(pos[0], pos[1], 10, 10))

    pygame.draw.rect(game_window, white, pygame.Rect(fruit_pos[0], fruit_pos[1], 10, 10))

    # game over
    if snake_pos[0] < 0 or snake_pos[0] > win_x-10:
        game_over()
    if snake_pos[1] < 0 or snake_pos[1] > win_y-10:
        game_over()
    
    # snake eating itself
    for block in snake_body[1:]:
        if snake_pos[0] == block[0] and snake_pos[1] == block[1]:
            game_over()
    
    # show score
    show_score(1, white, 'times new roman', 20)
    # refresh screen
    pygame.display.update()
    # refresh rate
    fps.tick(speed)




"""
Upgrades
- boot up splash screen
- main menu
    - play
    - high scores
    - settings
        - sfx
        - color picker
    - credits
- score log
- game over menu
    - log score
        - prompt for player name
        - player name, date, time, score
    - main menu
    - play again

"""