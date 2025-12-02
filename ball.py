from pico2d import load_image

import common
import game_world
import game_framework
import random

from state_machine import StateMachine

class Ball:
    image = None

    def __init__(self, x = None, y = None):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x = x if x else random.randint(100, 1000)
        self.y = y if y else random.randint(100, 700)

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        pass

    def get_bb(self):
        return self.x - 10, self.y - 10, self.x + 10, self.y + 10

Balls = [Ball for _ in range(100)]