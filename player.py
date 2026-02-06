import pygame
from circleshape import CircleShape
import constants
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        # Call parent constructor with radius from constants
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0  # This is important for logging!
        self.shot_timer = 0 
    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        points = self.triangle()
        pygame.draw.polygon(screen, "white", points, constants.LINE_WIDTH)

    def rotate(self, dt):
        # Add to current rotation, don't replace it
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def update(self, dt):

        if self.shot_timer > 0:
            self.shot_timer -= dt


        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt) # Turn left
        if keys[pygame.K_d]:
            self.rotate(dt) # Turn right
        if keys[pygame.K_w]:
            self.move(dt) # Turn left
        if keys[pygame.K_s]:
            self.move(-dt) # Turn right
        if keys[pygame.K_SPACE]:
            self.shoot()


    def move(self, dt):

        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

        

    def shoot(self):

        # Check if cooldown timer has expired
        if self.shot_timer > 0:
            return  # Can't shoot yet

        # Create shot at player's position
        shot = Shot(self.position.x, self.position.y)
        
        # Set shot velocity in direction player is facing
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        shot.velocity = rotated_vector * constants.PLAYER_SHOOT_SPEED

        self.shot_timer = constants.PLAYER_SHOOT_COOLDOWN_SECONDS