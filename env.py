import gymnasium as gym
import numpy as np
from game.car import Car

class RacingEnv(gym.Env):
    def __init__(self):
        self.car = Car()
        self.action_space = gym.spaces.Box(low=-1, high=1, shape=(3,))
        self.observation_space = gym.spaces.Box(low=-np.inf, high=np.inf, shape=(4,))

    def reset(self, seed=None):
        self.car.reset()
        return self.car.get_state(), {}

    def step(self, action):
        throttle, brake, steering = action
        self.car.update(throttle, brake, steering)

        reward = self.car.speed
        done = self.car.x >= 750

        return self.car.get_state(), reward, done, False, {}
