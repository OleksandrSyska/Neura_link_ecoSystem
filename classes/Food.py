import pygame as g
from random import randint


class Food:
    def __init__(self, pos):
        self.energy = 25
        self.side = 6
        self.pos = g.Vector2(pos)

        self.rect = g.Rect(
            self.pos.x,
            self.pos.y,
            self.side,
            self.side
        )
        self.color = (255, 210, 40)

    def draw(self, sc):
        g.draw.rect(sc, self.color, self.rect)
        #g.draw.circle(sc, self.color, self.pos, self.radius)

    def get_pos(self):
        return self.pos