import pygame
import sys
import constants
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    # Create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Add classes to groups BEFORE creating instances
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    # Create asteroid field
    asteroid_field = AsteroidField()
    
    # Create player
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    print(Player, Player.__mro__)
    print(hasattr(player, "collides_with"))
    running = True
    while running:
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Calculate delta time
        dt = clock.tick(60) / 1000.0
        
        # Update all updatable objects
        updatable.update(dt)
        
        # COLLISION DETECTION - Check each asteroid for collision with player
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                pygame.quit()
                sys.exit(0)

                # NEW: COLLISION DETECTION - Shots vs Asteroids
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()        # Remove shot from all groups
                    asteroid.split()     # Split asteroid instead of killing itd.kill()    # Remove asteroid from all groups


        # Draw everything
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
    
    pygame.quit()

if __name__ == "__main__":
    main()
    