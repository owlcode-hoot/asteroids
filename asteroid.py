import pygame
from circleshape import CircleShape
from constants import *


class Asteroid(CircleShape):
    #needs own radius parameter because radius varies and is fed by the asteroidfield.py... somehow
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    #changes position based on velocity detached from framerate
    def update(self, dt):
        self.position += (self.velocity *dt)