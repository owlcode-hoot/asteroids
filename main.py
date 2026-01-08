import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    #framerate stuff
    clock = pygame.time.Clock()
    dt = 0

    #creating groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #assigns player groups and creates player p1
    Player.containers = (updatable, drawable)
    p1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    #assigns asteriod related groups and creates asteroid field
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    af = AsteroidField()

    #assigns shot groups
    Shot.containers = (shots, updatable, drawable)



    
    

    #game loop
    while True:
        log_state()
        #makes X button function
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        
        #redraws everything in new position
        for i in drawable:
            i.draw(screen)
        #updates new game states
        updatable.update(dt)

        #iterates over asteroids/shots detecting collision .kills them if they do 
        for i in asteroids:
            for s in shots:
                if s.collides_with(i):
                    log_event("asteroid_shot")
                    #removes Sprite class from all groups, still "exists" but is no longer updates, drawn or involved in group-based collision checks
                    s.kill()
                    i.split()
                    

        #iterates over asteroids, detects collision, if hit game ends and closes
        for i in asteroids:
            if i.collides_with(p1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        #makes drawn objects appear on screen 
        pygame.display.flip()
        #sets framerate
        dt = clock.tick(60) / 1000
        
        print(dt)

#conventional end, prevents main being called from anything but explicit calls in console
if __name__ == "__main__":
    main()
