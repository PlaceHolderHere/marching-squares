import pygame
import random

# -- CONSTANTS --
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
CELL_SIZE_PX = 10
GRID_SIZE_X = SCREEN_WIDTH // CELL_SIZE_PX + 1
GRID_SIZE_Y = SCREEN_HEIGHT // CELL_SIZE_PX + 1
# Each Set represents the relative coordinates to the 2 end points of a line
# Add REL_COORDINATES[i] to x/y
RELATIVE_COORDINATES = {0: 0, 1: CELL_SIZE_PX // 2, 2: CELL_SIZE_PX}
RELATIVE_LINE_COORDINATES = {
        0: [],
        1: [((1, 2), (2, 1))],
        2: [((1, 0), (2, 1))],
        3: [((1, 0), (1, 2))],
        4: [((0, 1), (1, 2))],
        5: [((0, 1), (2, 1))],
        6: [((0, 1), (1, 2)), ((1, 0), (2, 1))],
        7: [((0, 1), (1, 0))],
        8: [((0, 1), (1, 0))],
        9: [((0, 1), (1, 0)), ((1, 2), (2, 1))],
        10: [((0, 1), (2, 1))],
        11: [((0, 1), (1, 2))],
        12: [((1, 0), (1, 2))],
        13: [((1, 0), (2, 1))],
        14: [((1, 2), (2, 1))],
        15: []
}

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

def draw_lines(cell_index, row_index, col_index):
        for line in RELATIVE_LINE_COORDINATES[cell_index]:
                pygame.draw.line(WIN, (255, 255, 255),
                                 (col_index * CELL_SIZE_PX + RELATIVE_COORDINATES[line[0][0]], row_index * CELL_SIZE_PX + RELATIVE_COORDINATES[line[0][1]]),
                                 (col_index * CELL_SIZE_PX + RELATIVE_COORDINATES[line[1][0]], row_index * CELL_SIZE_PX + RELATIVE_COORDINATES[line[1][1]]))


def marching_squares_lines(grid):
        for row_index in range(GRID_SIZE_Y - 1):
                for col_index in range(GRID_SIZE_X - 1):
                        cell_index = get_active_points(grid, row_index, col_index, 1)
                        draw_lines(cell_index, row_index, col_index)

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
        marching_squares_lines(grid_values)

        pygame.display.update()
