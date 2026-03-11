
import pygame

# 1. Setup
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Fartz Are Us")
clock = pygame.time.Clock() # Controls the frame rate
running = True

# 2. The Game Loop
while running:
    # A. Check for "Events" (Input)
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # If user clicks the 'X'
            running = False

    # B. Update Game Logic (Math goes here later!)
    
    # C. Draw/Render
    screen.fill("black") # Clean the slate
    
    # (This is where you'll draw your car or shapes)
    
    pygame.display.flip() # Update the actual screen

    # D. Maintain Frame Rate (60 FPS)
    clock.tick(60)

# 3. Cleanup
pygame.quit()