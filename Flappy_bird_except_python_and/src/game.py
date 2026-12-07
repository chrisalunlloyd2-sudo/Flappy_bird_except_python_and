import pygame

class Game:
    """Game (class)."""
    def __init__(self):
        """Init (function)."""
        self.screen = pygame.display.set_mode((640, 480))
        self.clock = pygame.time.Clock()

    def run(self):
        """Run (function)."""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.screen.fill((255, 255, 255))
            pygame.display.flip()
            self.clock.tick(60)
