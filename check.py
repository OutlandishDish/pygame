
import pygame

# Initialize all imported pygame modules
pygame.init()

# Check and print the version to be sure it's the Community Edition
print(f"Pygame version: {pygame.version.ver}")

# Create a simple window (Width, Height)
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Success! 3.14 is Alive")

# Fill the background with a nice color (R, G, B)
screen.fill((30, 150, 30)) # A racing green!
pygame.display.flip()

print("If you see a Green Window, everything is installed correctly!")

# Keep it open for 5 seconds so you can see it
pygame.time.delay(5000)

pygame.quit()