import pygame
import sys

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 900, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Colors
SPACE_BLACK = (10, 10, 20)
SHIP_WHITE = (230, 230, 230)
PAD_BROWN = (139, 69, 19)

# Ship Variables
ship = pygame.Rect(375, 50, 40, 40)
velocity_y = 0
gravity = 0.1
thrust = -0.3

# Landing Pad
pad = pygame.Rect(350, 550, 100, 20)

running = True
while running:
    # 1. Input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]: # Thrust
        velocity_y += thrust

    # 2. Physics (The "Sim" part)
    velocity_y += gravity
    ship.y += velocity_y

    # 3. Collision Logic
    if ship.colliderect(pad):
        if velocity_y < 5: # Safe landing speed
            print("Perfect Landing!")
        else:
            print("Killed the crew! Too fast!")
        running = False # End for now

    # 4. Drawing
    screen.fill(SPACE_BLACK)
    pygame.draw.rect(screen, SHIP_WHITE, ship) # The Ship
    pygame.draw.rect(screen, PAD_BROWN, pad)   # The Landing Pad
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()