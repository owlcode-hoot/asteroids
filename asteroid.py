import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event


class Asteroid(CircleShape):
    #needs own radius parameter because radius varies and is fed by the asteroidfield.py... somehow
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    #changes position based on velocity detached from framerate
    def update(self, dt):
        self.position += (self.velocity *dt)

    #splits asteroids when they're killed, if smallest size will not split
    def split(self,):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        #gens random angle betwee 30 and 50 degrees
        angle = random.uniform(30, 50)

        #makes new vectors rotated by the randomly generated angle for the new asteorids
        rotated_vector1 = self.velocity.rotate(angle)
        rotated_vector2 = self.velocity.rotate(angle * -1)
        #new asteroid radius, is 1 size smaller of the 3 types
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        #creating the new asteroids using the new variables defined for them and making them a bit faster
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = rotated_vector1 *1.2
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.velocity = rotated_vector2 *1.2

