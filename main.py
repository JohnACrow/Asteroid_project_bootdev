import pygame , sys
from constants import *
from logger import *
from player import *
from asteroid import *
from asteroidfeild import *
from shot import *

def main():

    print("Starting Asteroids with pygame version: VERSION")
    
# display Screen resolution     
    print(f"Screen wiidth: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock() 
    dt = 0

    #declare Groups 

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #declare containers 

    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    Shot.containers = (shots, drawable, updatable)

    # Create game objects

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
    
    asteroidfield = AsteroidField()

    #while true game runs

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            

# overwrite the screen data with blank black screen
        screen.fill("black")

# update game objects positions and rotations before drawing them to screen

        updatable.update(dt)

# Check for collisions 
        for object in asteroids:
            for bullet in shots:
                if bullet.collides_with(object):
                    log_event("asteroid_shot")
                    bullet.kill()
                    object.split()
        for object in asteroids:
           if player.collides_with(object):
               log_event("player_hit")
               print("Game over!")
               sys.exit()

# Draws objects to screen 

        for object in drawable:
            object.draw(screen)

# Game clock 60 frames per second 

        dt = clock.tick(60) / 1000
        pygame.display.flip()

if __name__ == "__main__":
    main()
