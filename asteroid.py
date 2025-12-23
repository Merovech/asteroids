from circleshape import *
import constants
import pygame
import random
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        # Set position instead of X,Y because the velocity vector also has the angle
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius < constants.ASTEROID_MIN_RADIUS:
            # Dead, cannot split further
            return

        # Split
        log_event("asteroid_split")

        new_angle = random.uniform(20, 50)
        a1_velocity = self.velocity.rotate(new_angle)
        a2_velocity = self.velocity.rotate(-new_angle)
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS

        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)

        a1.velocity = a1_velocity * 1.2
        a2.velocity = a2_velocity * 1.2