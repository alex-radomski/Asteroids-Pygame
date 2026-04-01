


import pygame

from circleshape import CircleShape
from constants import SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x: int, y: int):
        super().__init__(x, y, SHOT_RADIUS)


    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "green", self.position, self.radius, SHOT_RADIUS)


    def update(self, dt: float):
        self.position += self.velocity * dt
