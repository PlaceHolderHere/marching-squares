import pygame
import random

# -- CONSTANTS --
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
CELL_SIZE_PX = 10
GRID_SIZE_X = SCREEN_WIDTH // CELL_SIZE_PX + 1
GRID_SIZE_Y = SCREEN_HEIGHT // CELL_SIZE_PX + 1

# -- Global Variables --
running = True
grid_values = [[0 for i in range(GRID_SIZE_X)] for e in range(GRID_SIZE_Y)]

# -- Pygame Init --
pygame.init()
pygame.display.set_caption("Marching Squares")
WIN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# -- Functions --
def update_grid_values(grid):
        for row_index, row in enumerate(grid):
                for col_index, col in enumerate(row):
                        grid[row_index][col_index] = random.randint(0, 1)

# Returns which points in a grid exceed a certain value, represented in binary
# Top Left = 1000; Bottom Right = 0001
def get_active_points(grid, row_index, col_index, min_value):
        if row_index >= len(grid) - 1:
                return -1
        if col_index >= len(grid[0]) - 1:
                return -1

        output = 0

        # Top Left
        if grid[row_index][col_index] >= min_value:
                output += 8

        # Bottom Left
        if grid[row_index + 1][col_index] >= min_value:
                output += 4

        # Top Right
        if grid[row_index][col_index + 1] >= min_value:
                output += 2

        # Bottom Right
        if grid[row_index + 1][col_index + 1] >= min_value:
                output += 1

        return output

def draw_grid_points(grid):
        for row_index, row in enumerate(grid):
                for col_index, col in enumerate(row):
                        pygame.draw.circle(WIN, (col*255, col*255, col*255), (
                            col_index * CELL_SIZE_PX, row_index * CELL_SIZE_PX), 1)

# Game Loop
update_grid_values(grid_values)
while running:
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        running = False

        WIN.fill((0, 0, 0))

        draw_grid_points(grid_values)

        pygame.display.update()
