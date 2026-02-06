import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event
import constants

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        # Parent constructor handles adding to groups
        super().__init__(x, y, radius)
        # Don't set velocity here - AsteroidField will set it

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        

    def split(self):
        # Kill the current asteroid (it's destroyed)
        self.kill()
        
        # If it's a small asteroid (minimum size), just disappear
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        
        # Log the split event
        log_event("asteroid_split")
        
        # Generate random split angle between 20 and 50 degrees
        split_angle = random.uniform(20, 50)
        
        # Create two new velocity vectors by rotating in opposite directions
        velocity1 = self.velocity.rotate(split_angle)
        velocity2 = self.velocity.rotate(-split_angle)
        
        # Calculate new radius (one size smaller)
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        
        # Make new asteroids move faster (scale by 1.2)
        velocity1 *= 1.2
        velocity2 *= 1.2
        
        # Create two new asteroids at the same position
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        
        # Set their velocities
        asteroid1.velocity = velocity1
        asteroid2.velocity = velocity2