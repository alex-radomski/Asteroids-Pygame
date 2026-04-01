


import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: int, y: int, radius: float):
        super().__init__(x, y, radius)
    

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    
    def update(self, dt: float):
        self.position += self.velocity * dt
    

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        
        vector_one = self.velocity.rotate(random.uniform(20,50))
        vector_two = self.velocity.rotate(random.uniform(-20,-50))
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_one = Asteroid(self.position[0],self.position[1],new_radius)
        asteroid_two = Asteroid(self.position[0],self.position[1],new_radius)
        asteroid_one.velocity = vector_one * 1.2
        asteroid_two.velocity = vector_two * 1.2