import pygame
from circleshape import CircleShape
from constants import *
from shot import Shot
#player object that looks like a triangle but is really a circle, and all the things it can do
class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        
        self.rotation = 0
        self.shot_cooldown = 0

    #player object that's drawn to screen
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt 

    #player inputs and what the buttons call
    def update(self, dt):
        keys = pygame.key.get_pressed()
        #decreasing shot cd each frame
        self.shot_cooldown -= dt

        if keys[pygame.K_a]:
            self.rotate(dt * -1)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(dt * -1)

        #put shot cooldown here; update is already concerned with input and WHEN actions occur. shoot function is what's happening after it's called
        if keys[pygame.K_SPACE] and self.shot_cooldown <= 0:
            self.shoot()
            self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        
            
    #linear movement
    def move(self, dt):
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    #creates a shot that travels in a straight line from player with unique starting velocity
    def shoot(self,):
        #spawns shot on player, feeds in the unpacked components of vector self.position inhereted from circleshape
        shot = Shot(self.position.x, self.position.y)
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        #doesn't use *dt because its initial velocity, unlike player move, shot velocity is updated in its own update fucntion
        rotated_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED
        shot.velocity = rotated_with_speed_vector

        