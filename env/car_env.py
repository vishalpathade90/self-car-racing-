import gymnasium as gym
from gymnasium import spaces
import numpy as np
import math

class CarEnv(gym.Env):

    def __init__(self):
        super(CarEnv, self).__init__()

        self.width = 800
        self.height = 600

        self.action_space = spaces.Discrete(4)

        self.observation_space = spaces.Box(
            low=0,
            high=1000,
            shape=(6,),
            dtype=np.float32
        )

        self.reset()

    def reset(self, seed=None, options=None):

        self.car_x = 100
        self.car_y = 300

        self.speed = 0
        self.angle = 0

        self.steps = 0

        obs = np.array([
            self.car_x,
            self.car_y,
            self.speed,
            self.angle,
            self.width - self.car_x,
            self.height - self.car_y
        ], dtype=np.float32)

        return obs, {}

    def step(self, action):
        reward = 0
        done = False

        if action == 0:
            self.angle -= 5

        elif action == 1:
            self.angle += 5

        elif action == 2:
            self.speed += 0.5

        elif action == 3:
            self.speed -= 0.2

        self.speed = max(0, min(self.speed, 10))

        rad = math.radians(self.angle)

        self.car_x += self.speed * math.cos(rad)
        self.car_y += self.speed * math.sin(rad)

        self.steps += 1
        reward += self.speed

        if (
            self.car_x <= 0 or
            self.car_x >= self.width or
            self.car_y <= 0 or
            self.car_y >= self.height
        ):
            reward = -100
            done = True

        if self.steps > 1000:
            done = True

        obs = np.array([
            self.car_x,
            self.car_y,
            self.speed,
            self.angle,
            self.width - self.car_x,
            self.height - self.car_y
        ], dtype=np.float32)
        return obs, reward, done, False, {}
