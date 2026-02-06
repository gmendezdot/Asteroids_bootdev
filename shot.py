import pygame
from circleshape import CircleShape
import constants

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.SHOT_RADIUS)
    
    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            (int(self.position.x), int(self.position.y)),
            self.radius,
            constants.LINE_WIDTH
        )
    
    def update(self, dt):
        # Move based on velocity (set by Player.shoot() method)
        self.position += self.velocity * dt