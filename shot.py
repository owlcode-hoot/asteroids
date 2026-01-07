import pygame
from circleshape import CircleShape
from constants import *


class Shot(CircleShape):
    #doesn't need it's own radius parameter, you feed the constant into the inheretited constructor
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    #the velocity is detached from framerate by connecting it to dt (i don't understand why but it does)
    def update(self, dt):
        self.position += (self.velocity *dt)