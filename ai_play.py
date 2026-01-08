import pygame
from stable_baselines3 import PPO
from ml.env import RacingEnv
from game.track import Track

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

model = PPO.load("drivatar_ai")
env = RacingEnv()
obs, _ = env.reset()

track = Track()
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    action, _ = model.predict(obs, deterministic=True)
    obs, reward, done, _, _ = env.step(action)

    track.draw(screen)
    pygame.draw.circle(
        screen,
        (255, 60, 60),
        (int(obs[0]), int(obs[1])),
        10
    )
    pygame.display.flip()

    if done:
        print("🏁 AI FINISHED THE RACE!")
        pygame.time.wait(2000)
        running = False

pygame.quit()
import pygame
from stable_baselines3 import PPO
from ml.env import RacingEnv
from game.track import Track

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

model = PPO.load("drivatar_ai")
env = RacingEnv()
obs, _ = env.reset()

track = Track()
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    action, _ = model.predict(obs, deterministic=True)
    obs, reward, done, _, _ = env.step(action)

    track.draw(screen)
    pygame.draw.circle(
        screen,
        (255, 60, 60),
        (int(obs[0]), int(obs[1])),
        10
    )
    pygame.display.flip()

    if done:
        print("🏁 AI FINISHED THE RACE!")
        pygame.time.wait(2000)
        running = False

pygame.quit()
