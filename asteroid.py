from circleshape import CircleShape
from constants import LINE_WIDTH, COLOR
import pygame


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.line_width = LINE_WIDTH

    def draw(self, screen):
        pygame.draw.circle(screen, COLOR, self.position, self.radius, self.line_width)

    def update(self, dt):
        self.position += self.velocity * dt

