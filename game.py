import pygame
import csv
from game.car import Car
from game.track import Track

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

car = Car()
track = Track()

running = True

with open("data/player_runs.csv", "a", newline="") as f:
    writer = csv.writer(f)

    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        throttle = 1 if keys[pygame.K_UP] else 0
        brake = 1 if keys[pygame.K_DOWN] else 0
        steering = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT])

        car.update(throttle, brake, steering)

        writer.writerow([car.x, car.y, car.speed, car.angle])

        track.draw(screen)
        pygame.draw.circle(screen, (0, 200, 255), (int(car.x), int(car.y)), 10)
        pygame.display.flip()

pygame.quit()
