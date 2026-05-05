from constants import *
from circleshape import *
from logger import log_event
import random

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.center = (x, y)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
            self.kill()
            if self.radius < ASTEROID_MIN_RADIUS:
                 return
            log_event("asteroid_split")
            angle = random.uniform(20, 50)

            new_asteroid_velocity1 = self.velocity.rotate(angle)
            new_asteroid_velocity2 = self.velocity.rotate(-angle)


            new_asteroids_radius = self.radius - ASTEROID_MIN_RADIUS
            
            new_asteroid1 = Asteroid(self.position, self.position, new_asteroids_radius)
            new_asteroid1.velocity += new_asteroid_velocity1 * 1.2
            
            new_asteroid2 = Asteroid(self.position, self.position, new_asteroids_radius)
            new_asteroid2.velocity += new_asteroid_velocity2 * 1.2