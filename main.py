import pygame
import sys

# Constants
WIDTH = 800
HEIGHT = 800
WIN_TITLE = "A* Pathfinding Visualizer"
BG_COLOR = (255, 255, 255)

def main():
    pygame.init()
    win = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(WIN_TITLE)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        win.fill(BG_COLOR)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
