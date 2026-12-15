
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 700
SIZE = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()


pygame.draw.rect(screen, (255, 220, 100), (290, 390, 50, 60))
pygame.draw.rect(screen, (255, 220, 100), (460, 390, 50, 60))

pygame.draw.rect(screen, (255, 220, 100), (290, 490, 50, 60))
pygame.draw.rect(screen, (255, 220, 100), (460, 490, 50, 60))

pygame.draw.rect(screen, (255, 220, 100), (290, 590, 50, 60))
pygame.draw.rect(screen, (255, 220, 100), (460, 590, 50, 60))
