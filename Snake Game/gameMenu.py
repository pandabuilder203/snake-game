import pygame
import sys
import snakeGameClass
import highScores
import options

class MainMenu:
    def __init__(self):
        pygame.init()
        self.screen_width = 800
        self.screen_height = 600
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.title_font = pygame.font.Font(None, 64)
        self.menu_items = [
            {"text": "Play Game", "x": self.screen_width // 2, "y": 200},
            {"text": "Options", "x": self.screen_width // 2, "y": 300},
            {"text": "High Scores", "x": self.screen_width // 2, "y": 400},
            {"text": "Quit", "x": self.screen_width // 2, "y": 500}
        ]
        self.selected_item = 0

    def draw_menu(self):
        self.screen.fill((0, 0, 0))
        title = self.title_font.render("Main Menu", True, (255, 255, 255))
        title_rect = title.get_rect(center=(self.screen_width // 2, 100))
        self.screen.blit(title, title_rect)

        for i, item in enumerate(self.menu_items):
            color = (255, 255, 255)
            if i == self.selected_item:
                color = (255, 0, 0)
            text = self.font.render(item["text"], True, color)
            text_rect = text.get_rect(center=(item["x"], item["y"]))
            self.screen.blit(text, text_rect)

        pygame.display.flip()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_item = (self.selected_item - 1) % len(self.menu_items)
                if event.key == pygame.K_DOWN:
                    self.selected_item = (self.selected_item + 1) % len(self.menu_items)
                if event.key == pygame.K_RETURN:
                    if self.selected_item == 0:
                        # Play game logic here
                        print("Play game selected")
                        game = snakeGameClass.SnakeGame()
                        game.reset_game()
                        game.run()
                    elif self.selected_item == 1:
                        # Options logic here
                        print("Options selected")
                        optionsmen = options.OptionsMenu()
                        optionsmen.run()
                    elif self.selected_item == 2:
                        # high scores logic here
                        print("High scores selected")
                        show_scores = highScores.ScrollScores()
                        show_scores.run()
                    elif self.selected_item == 3:
                        pygame.quit()
                        sys.exit()

    def run(self):
        while True:
            self.handle_events()
            self.draw_menu()
            self.clock.tick(60)

"""if __name__ == "__main__":
    menu = MainMenu()
    menu.run()"""