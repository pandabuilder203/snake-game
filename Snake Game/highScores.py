import pygame
import gameMenu
import sys

class ScrollScores:
    def __init__(self):
        pygame.init()
        self.win_x = 700
        self.win_y = 500
        self.score_win = pygame.display.set_mode((self.win_x, self.win_y))
        pygame.display.set_caption("High Scores")
        self.colors = {
            'black': pygame.Color(0, 0, 0),
            'white': pygame.Color(255, 255, 255),
            'red': pygame.Color(255, 0, 0),
            'green': pygame.Color(0, 255, 0),
            'blue': pygame.Color(0, 0, 255)
        }
        self.score_font = pygame.font.SysFont('times new roman', 20)
        self.back_font = pygame.font.SysFont('times new roman', 30)
        self.all_scores = self.load_scores()
        self.render_lines = self.render_score_lines()
        self.scroll_y = 75
        self.scroll_speed = 1

    def load_scores(self):
        try:
            with open('scores.txt', 'r') as file:
                return file.readlines()
        except FileNotFoundError:
            return ["No scores available"]

    def render_score_lines(self):
        render_lines = []
        for line in self.all_scores:
            text_surface = self.score_font.render(line.strip(), True, self.colors['white'])
            render_lines.append(text_surface)
        return render_lines

    def run(self):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        menu = gameMenu.MainMenu()
                        menu.run()
                        # Return to main menu
                        return
            self.score_win.fill(self.colors['black'])
            self.y_offset = self.scroll_y
            for line_surface in self.render_lines:
                self.score_win.blit(line_surface, (50, self.y_offset))
                self.y_offset += self.score_font.get_linesize()
            self.scroll_y -= self.scroll_speed
            if self.scroll_y < -sum(s.get_height() for s in self.render_lines) - self.win_y:
                self.scroll_y = self.win_y
            back_text = self.back_font.render("Press ESC to go back", True, self.colors['white'])
            self.score_win.blit(back_text, (200, self.win_y - 50))
            pygame.display.flip()
            clock.tick(60)

if __name__ == "__main__":
    scores = ScrollScores()
    scores.run()