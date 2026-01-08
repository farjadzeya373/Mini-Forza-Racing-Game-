import numpy as np

class Car:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = 100.0
        self.y = 300.0
        self.speed = 0.0
        self.angle = 0.0

    def update(self, throttle, brake, steering):
        self.speed += throttle * 0.4
        self.speed -= brake * 0.6
        self.speed = np.clip(self.speed, 0, 10)

        self.angle += steering * 4

        rad = np.radians(self.angle)
        self.x += self.speed * np.cos(rad)
        self.y += self.speed * np.sin(rad)

    def get_state(self):
        return np.array([self.x, self.y, self.speed, self.angle], dtype=np.float32)
