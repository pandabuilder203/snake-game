import pygame
import time
import random
import datetime
import gameMenu

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.speed = 15
        self.win_x = 700
        self.win_y = 500

        try:
            with open('color_scheme.txt', 'r') as file:
                scheme = file.read()
                if scheme == 'dark':
                    self.colors = {
                        'background': (0, 0, 0),
                        'snake': (0, 255, 0),
                        'text': (255, 255, 255)
                    }
                elif scheme == 'light':
                    self.colors = {
                        'background': (255, 255, 255),
                        'snake': (255, 0, 0),
                        'text': (0, 0, 0)
                    }
                elif scheme == 'neon':
                    self.colors = {
                        'background': (0,30,255),
                        'snake': (255,231,0),
                        'text': (240,0,255)
                    }
        except FileNotFoundError:
            self.colors = {
                'background': (0, 0, 0),
                'snake': (0, 255, 0),
                'text': (255, 255, 255)
            }
        self.game_window = pygame.display.set_mode((self.win_x, self.win_y))
        pygame.display.set_caption("Snake")
        self.fps = pygame.time.Clock()
        self.reset_game()

    def reset_game(self):
        self.snake_pos = [100, 50]
        self.snake_body = [[100, 50], [90, 50], [80, 50], [70, 50]]
        self.fruit_pos = [random.randrange(1, (self.win_x // 10)) * 10, random.randrange(1, (self.win_y // 10)) * 10]
        self.fruit_spawn = True
        self.direction = 'RIGHT'
        self.change_to = self.direction
        self.score = 0

    def show_score(self):
        score_font = pygame.font.SysFont('times new roman', 20)
        score_surface = score_font.render('Score : ' + str(self.score), True, self.colors['white'])
        score_rect = score_surface.get_rect()
        self.game_window.blit(score_surface, score_rect)

    def game_over(self):
        go_font = pygame.font.SysFont('times new roman', 50)
        go_surface = go_font.render('Score is : ' + str(self.score), True, self.colors['text'])
        go_rect = go_surface.get_rect()
        go_rect.midtop = (self.win_x / 2, self.win_y / 4)
        self.game_window.blit(go_surface, go_rect)
        pygame.display.flip()
        with open('scores.txt', 'a') as file:
            file.write(f"\n{self.score}")
            print("Score Appended")
        time.sleep(4)
        menu = gameMenu.MainMenu()
        menu.run()
        #pygame.quit()
        #quit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.change_to = 'UP'
                if event.key == pygame.K_DOWN:
                    self.change_to = 'DOWN'
                if event.key == pygame.K_LEFT:
                    self.change_to = 'LEFT'
                if event.key == pygame.K_RIGHT:
                    self.change_to = 'RIGHT'

    def update_direction(self):
        if self.change_to == 'UP' and self.direction != 'DOWN':
            self.direction = 'UP'
        if self.change_to == 'DOWN' and self.direction != 'UP':
            self.direction = 'DOWN'
        if self.change_to == 'LEFT' and self.direction != 'RIGHT':
            self.direction = 'LEFT'
        if self.change_to == 'RIGHT' and self.direction != 'LEFT':
            self.direction = 'RIGHT'

    def move_snake(self):
        if self.direction == 'UP':
            self.snake_pos[1] -= 10
        if self.direction == 'DOWN':
            self.snake_pos[1] += 10
        if self.direction == 'LEFT':
            self.snake_pos[0] -= 10
        if self.direction == 'RIGHT':
            self.snake_pos[0] += 10

    def update_snake_body(self):
        self.snake_body.insert(0, list(self.snake_pos))
        if self.snake_pos[0] == self.fruit_pos[0] and self.snake_pos[1] == self.fruit_pos[1]:
            self.score += 10
            self.fruit_spawn = False
        else:
            self.snake_body.pop()

        if not self.fruit_spawn:
            self.fruit_pos = [random.randrange(1, (self.win_x // 10)) * 10, random.randrange(1, (self.win_y // 10)) * 10]
            self.fruit_spawn = True

    def check_game_over(self):
        if (self.snake_pos[0] < 0 or self.snake_pos[0] > self.win_x - 10 or
            self.snake_pos[1] < 0 or self.snake_pos[1] > self.win_y - 10):
            self.game_over()
        for block in self.snake_body[1:]:
            if self.snake_pos[0] == block[0] and self.snake_pos[1] == block[1]:
                self.game_over()

    def draw_game(self):
        self.game_window.fill(self.colors['background'])
        for pos in self.snake_body:
            pygame.draw.rect(self.game_window, self.colors['snake'], pygame.Rect(pos[0], pos[1], 10, 10))
        pygame.draw.rect(self.game_window, self.colors['text'], pygame.Rect(self.fruit_pos[0], self.fruit_pos[1], 10, 10))
        score_font = pygame.font.SysFont('times new roman', 20)
        score_surface = score_font.render('Score : ' + str(self.score), True, self.colors['text'])
        score_rect = score_surface.get_rect()
        self.game_window.blit(score_surface, score_rect)
        pygame.display.update()

    def run(self):
        while True:
            self.handle_events()
            self.update_direction()
            self.move_snake()
            self.update_snake_body()
            self.check_game_over()
            self.draw_game()
            self.fps.tick(self.speed)

"""if __name__ == "__main__":
    game = SnakeGame()
    game.run()"""