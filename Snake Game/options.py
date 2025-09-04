import pygame
import sys
import gameMenu

class OptionsMenu:
    def __init__(self):
        pygame.init()
        self.win_x = 700
        self.win_y = 500
        self.options_win = pygame.display.set_mode((self.win_x, self.win_y))
        pygame.display.set_caption("Options Menu")
        self.font = pygame.font.SysFont('times new roman', 30)
        self.colors = {
            'black': pygame.Color(0, 0, 0),
            'white': pygame.Color(255, 255, 255),
            'red': pygame.Color(255, 0, 0),
            'green': pygame.Color(0, 255, 0),
            'blue': pygame.Color(0, 0, 255),
            'neon light blue': pygame.Color(77,238,234),
            'neon green': pygame.Color(116,238,21),
            'neon yellow': pygame.Color(255,231,0),
            'neon purple': pygame.Color(240,0,255),
            'neon dark blue': pygame.Color(0,30,255)
        }
        self.color_schemes = {
            'dark': {
                'background': (0, 0, 0),
                'snake': (0, 255, 0),
                'text': (255, 255, 255)
            },
            'light': {
                'background': (255, 255, 255),
                'snake': (255, 0, 0),
                'text': (0, 0, 0)
            },
            'neon': {
                'background': (0,30,255),
                'snake': (255,231,0),
                'text': (240,0,255)
            }
        }
        self.selected_scheme = list(self.color_schemes.keys())[0]
        self.back_button = pygame.Rect(10, 10, 100, 50)

    def draw_options(self):
        self.options_win.fill((0, 0, 0))
        for i, scheme in enumerate(self.color_schemes.keys()):
            if scheme == self.selected_scheme:
                color = (255, 0, 0)
            else:
                color = (255, 255, 255)
            text_surface = self.font.render(scheme.capitalize(), True, color)
            self.options_win.blit(text_surface, (100, 100 + i * 50))

        #text_surface = self.font.render("Press UP or DOWN to change scheme", True, (255, 255, 255))
        #self.options_win.blit(text_surface, (100, 300))

        text_surface = self.font.render("Press ESC or click Back to go back", True, (255, 255, 255))
        self.options_win.blit(text_surface, (100, 400))

        pygame.draw.rect(self.options_win, (255, 255, 255), self.back_button)
        back_text = self.font.render("Back", True, (0, 0, 0))
        back_text_rect = back_text.get_rect(center=self.back_button.center)
        self.options_win.blit(back_text, back_text_rect)

    def run(self):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        with open('color_scheme.txt', 'w') as file:
                            file.write(self.selected_scheme)
                        menu = gameMenu.MainMenu()
                        menu.run()
                        return
                    if event.key == pygame.K_UP:
                        schemes = list(self.color_schemes.keys())
                        self.selected_scheme = schemes[(schemes.index(self.selected_scheme) - 1) % len(schemes)]
                    if event.key == pygame.K_DOWN:
                        schemes = list(self.color_schemes.keys())
                        self.selected_scheme = schemes[(schemes.index(self.selected_scheme) + 1) % len(schemes)]
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.back_button.collidepoint(event.pos):
                        with open('color_scheme.txt', 'w') as file:
                            file.write(self.selected_scheme)
                        menu = gameMenu.MainMenu()
                        menu.run()
                        return
            self.draw_options()
            pygame.display.flip()
            clock.tick(60)

if __name__ == "__main__":
    options = OptionsMenu()
    options.run()