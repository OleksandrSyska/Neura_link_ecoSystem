import pygame as g
from random import randint


class Food:
    def __init__(self, pos):
        self.energy = 25
        self.radius = 6
        self.pos = g.Vector2(pos) # FIXME DO JUST RECT

        self.rect = g.Rect(
            self.pos.x - self.radius,
            self.pos.y - self.radius,
            self.radius * 2,
            self.radius * 2
        )

        self.color = (255, 210, 40)

    def draw(self, sc):
        g.draw.circle(sc, self.color, self.pos, self.radius)

    def get_rect(self):
        return self.rect