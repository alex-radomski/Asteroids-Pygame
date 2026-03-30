from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, PLAYER_RADIUS, PLAYER_SPEED, PLAYER_TURN_SPEED


class Player(CircleShape):
    def __init__(self, x: int, y: int):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        


    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius # type: ignore
        b = self.position - forward * self.radius - right # type: ignore
        c = self.position - forward * self.radius + right # type: ignore
        return [a, b, c]
    

    def draw(self, screen: pygame.Surface):
        pygame.draw.polygon(screen, "blue", self.triangle(), LINE_WIDTH) # type: ignore


    def rotate(self, dt: float):
        self.rotation += PLAYER_TURN_SPEED * dt

    
    def update(self, dt: float):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        
    

    def move(self, dt: float):
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_speed_vector