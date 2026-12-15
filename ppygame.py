# pygame template

import pygame
import random

pygame.init()

WIDTH = 900
HEIGHT = 900
SIZE = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

# ---------------------------
# Initialize global variables

circle_x = WIDTH//2
circle_y = 200
circle_radius = 30
circle_speed_x = random.randint(0,90)
circle_speed_y = random.randint(0,50)
circle_d_x = 0
circle_d_y = 0
# ---------------------------

running = True
while running:
    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # GAME STATE UPDATES
    if circle_x >= WIDTH - circle_radius or circle_x <= circle_radius:
        circle_speed_x = -circle_speed_x
    if circle_y >= HEIGHT - circle_radius or circle_y <= circle_radius:
        circle_speed_y = - circle_speed_y
    
    circle_x += circle_d_x
    circle_y += circle_d_y

    circle_x += circle_speed_x
    circle_y += circle_speed_y
    # All game math and comparisons happen here

    # DRAWING
    screen.fill((255, 255, 255))  # always the first drawing command

    pygame.draw.circle(screen, (0, 0, 255), (circle_x, circle_y), circle_radius)

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(30)
    #---------------------------


pygame.quit()