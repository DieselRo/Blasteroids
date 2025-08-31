import circleshape 
import pygame
from constants import *
import random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        split_angle = random.randint(20, 60)
        sp_ang1 = self.velocity.rotate(split_angle)
        sp_ang2 = self.velocity.rotate(-split_angle)
        sp_rd1 = self.radius - ASTEROID_MIN_RADIUS
        sp_rd2 = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, sp_rd1)
        asteroid1.velocity = sp_ang1 * 1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, sp_rd2)
        asteroid2.velocity = sp_ang2 * 1.2
        
        
        
    
    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += self.velocity * dt