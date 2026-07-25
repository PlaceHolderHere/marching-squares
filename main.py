import pygame

# -- CONSTANTS --
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800

# -- Global Variables --
running = True

# -- Pygame Init --
pygame.init()
pygame.display.set_caption("Marching Squares")
WIN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Game Loop
while running:
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        running = False

        pygame.display.update()
