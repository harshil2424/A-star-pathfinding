import pygame
import sys
from settings import *
from node import Node
from algorithm import algorithm

pygame.font.init()
FONT = pygame.font.SysFont('arial', 20)

class Button:
    def __init__(self, x, y, width, height, text, action):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.action = action
        self.color = BUTTON_COLOR

    def draw(self, win):
        mouse_pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            self.color = BUTTON_HOVER_COLOR
        else:
            self.color = BUTTON_COLOR
            
        pygame.draw.rect(win, self.color, self.rect)
        pygame.draw.rect(win, BLACK, self.rect, 2)
        
        text_surf = FONT.render(self.text, True, TEXT_COLOR)
        text_rect = text_surf.get_rect(center=self.rect.center)
        win.blit(text_surf, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

def make_grid(rows, width):
    grid = []
    gap = width // rows
    for i in range(rows):
        grid.append([])
        for j in range(rows):
            node = Node(i, j, gap, rows)
            grid[i].append(node)
    return grid

def draw_grid(win, rows, width):
    gap = width // rows
    for i in range(rows):
        pygame.draw.line(win, GREY, (0, i * gap), (width, i * gap))
        for j in range(rows):
            pygame.draw.line(win, GREY, (j * gap, 0), (j * gap, width))

def draw_buttons(win, buttons):
    pygame.draw.rect(win, WHITE, (0, WIDTH, WIDTH, TOOLBAR_HEIGHT))
    for button in buttons:
        button.draw(win)

def draw(win, grid, rows, width, buttons):
    win.fill(WHITE)
    
    # Draw Grid Area
    for row in grid:
        for node in row:
            node.draw(win)
    draw_grid(win, rows, width)
    
    # Draw Buttons
    draw_buttons(win, buttons)
    
    pygame.display.update()

def get_clicked_pos(pos, rows, width):
    gap = width // rows
    y, x = pos
    row = y // gap
    col = x // gap
    return row, col

def main(win, width):
    grid = make_grid(ROWS, width)

    start = None
    end = None
    
    # Interaction Modes
    MODE_START = "start"
    MODE_END = "end"
    MODE_WALL = "wall"
    current_mode = MODE_START # Default mode

    # Button setup
    btn_width = width // 5
    buttons = [
        Button(0, width, btn_width, TOOLBAR_HEIGHT, "Set Start", MODE_START),
        Button(btn_width, width, btn_width, TOOLBAR_HEIGHT, "Set End", MODE_END),
        Button(btn_width * 2, width, btn_width, TOOLBAR_HEIGHT, "Draw Walls", MODE_WALL),
        Button(btn_width * 3, width, btn_width, TOOLBAR_HEIGHT, "Run A*", "run"),
        Button(btn_width * 4, width, btn_width, TOOLBAR_HEIGHT, "Reset", "reset")
    ]

    run = True
    while run:
        draw(win, grid, ROWS, width, buttons)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if pygame.mouse.get_pressed()[0]: # LEFT CLICK
                pos = pygame.mouse.get_pos()
                
                # Check Button Clicks
                if pos[1] > width: # Clicked in toolbar area
                    for button in buttons:
                        if button.is_clicked(pos):
                            if button.action == "run":
                                if start and end:
                                    for row in grid:
                                        for node in row:
                                            node.update_neighbors(grid)
                                    algorithm(lambda: draw(win, grid, ROWS, width, buttons), grid, start, end)
                            elif button.action == "reset":
                                start = None
                                end = None
                                grid = make_grid(ROWS, width)
                                current_mode = MODE_START
                            else:
                                current_mode = button.action
                
                # Check Grid Clicks
                else:
                    row, col = get_clicked_pos(pos, ROWS, width)
                    if row < ROWS and col < ROWS:
                        node = grid[row][col]
                        
                        if current_mode == MODE_START:
                            if not start and node != end:
                                start = node
                                start.make_start()
                            else:
                                if start:
                                    start.reset()
                                start = node
                                start.make_start()
                                
                        elif current_mode == MODE_END:
                            if not end and node != start:
                                end = node
                                end.make_end()
                            else:
                                if end:
                                    end.reset()
                                end = node
                                end.make_end()
                                
                        elif current_mode == MODE_WALL:
                            if node != start and node != end:
                                node.make_barrier()

            elif pygame.mouse.get_pressed()[2]: # RIGHT CLICK (Erase)
                pos = pygame.mouse.get_pos()
                if pos[1] < width: # Only on grid
                    row, col = get_clicked_pos(pos, ROWS, width)
                    if row < ROWS and col < ROWS:
                        node = grid[row][col]
                        node.reset()
                        if node == start:
                            start = None
                        elif node == end:
                            end = None
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c: # Keep keyboard shortcut for convenience
                    start = None
                    end = None
                    grid = make_grid(ROWS, width)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    pygame.init()
    WIN = pygame.display.set_mode((WIDTH, WIDTH + TOOLBAR_HEIGHT))
    pygame.display.set_caption(WIN_TITLE)
    main(WIN, WIDTH)
