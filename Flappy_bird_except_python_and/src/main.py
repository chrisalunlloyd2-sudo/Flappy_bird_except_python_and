import pygame
import sys

from game import Game

def main():
    """Main (function)."""
    pygame.init()
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
