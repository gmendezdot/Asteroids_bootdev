import pygame
import constants
from player import Player
from logger import log_state

pygame.init()
screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
clock = pygame.time.Clock()

# Create player - variable name MUST be 'player'
player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)

# Run for 3 seconds (enough for logs)
for i in range(180):  # 60 FPS * 3 seconds
    # Check events to keep window responsive
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            break
    
    # Call log_state - this should capture 'player' variable
    log_state()
    
    # Draw
    screen.fill("black")
    player.draw(screen)
    pygame.display.flip()
    
    clock.tick(60)

pygame.quit()

# Check the log
import json
print("\n=== Log file contents ===")
with open('game_state.jsonl', 'r') as f:
    for line in f:
        data = json.loads(line)
        print(json.dumps(data, indent=2))