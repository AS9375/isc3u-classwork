import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Pumpkin")

NIGHT_SKY = (20, 15, 35)
PUMPKIN_ORANGE = (255, 117, 24)
PUMPKIN_SHADOW = (210, 85, 10)
STEM_GREEN = (45, 95, 45)
GLOW_YELLOW = (255, 215, 0)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()

def draw_pumpkin(surface, x, y):
    """Draws a pumpkin centered at (x, y)."""
    
    stem_rect = pygame.Rect(x - 12, y - 110, 24, 45)
    pygame.draw.rect(surface, STEM_GREEN, stem_rect, border_radius=6)
    
    pygame.draw.ellipse(surface, PUMPKIN_SHADOW, (x - 140, y - 30, 140, 160))
    pygame.draw.ellipse(surface, PUMPKIN_SHADOW, (x, y - 30, 140, 160))
    
    pygame.draw.ellipse(surface, PUMPKIN_ORANGE, (x - 110, y - 45, 120, 170))
    pygame.draw.ellipse(surface, PUMPKIN_ORANGE, (x - 10, y - 75, 120, 170))
    
    pygame.draw.ellipse(surface, PUMPKIN_ORANGE, (x - 65, y - 90, 130, 180))
    
    left_eye = [(x - 50, y - 20), (x - 20, y - 20), (x - 35, y - 55)]
    right_eye = [(x + 20, y - 20), (x + 50, y - 20), (x + 35, y - 55)]
    pygame.draw.polygon(surface, GLOW_YELLOW, left_eye)
    pygame.draw.polygon(surface, GLOW_YELLOW, right_eye)
    
    nose = [(x - 15, y + 5), (x + 15, y + 5), (x, y - 15)]
    pygame.draw.polygon(surface, GLOW_YELLOW, nose)
    
    mouth_points = [
        (x - 60, y + 25),
        (x - 40, y + 45),
        (x - 20, y + 30),
        (x, y + 50),
        (x + 20, y + 30),
        (x + 40, y + 45),
        (x + 60, y + 25),
        (x + 35, y + 65),
        (x - 35, y + 65),
    ]
    pygame.draw.polygon(surface, GLOW_YELLOW, mouth_points)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    screen.fill(NIGHT_SKY)
    
    draw_pumpkin(screen, WIDTH // 2, HEIGHT // 2)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()