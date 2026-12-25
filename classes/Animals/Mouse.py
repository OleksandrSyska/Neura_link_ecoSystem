from classes.Animals.Animal import Animal
import pygame as g
from math import hypot

class Mouse(Animal):
    def __init__(self, NS, SCW,SCH):
        image1 = g.image.load(
            "src/Animals/mouse_gpt_alpha3.png"
        ).convert_alpha()
        image2 = g.image.load(
            "src/Animals/mouse_gpt_alpha3_dead.png"
            ).convert_alpha()
        super().__init__(image1,image2,NS,SCW,SCH)

        self.species = "mouse"

        self.stats = {
            "max_speed": 2,
            "max_health": 1,
            "vision": 100
        }

        self.state["health"] = self.stats["max_health"]

    def move(self,inputs):
        if self.state["alive"] == 0:
            return
        if self.state["energy"] <= 0:
            super().die()
            return
        dx = dy = 0
        output = self.NS.predict(inputs)
        dx, dy, intensity = output
        length = hypot(dx, dy)
        if length > 0:
            dx /= length
            dy /= length
        intensity = (intensity + 1) / 2
        speed = intensity * self.stats["max_speed"]
        # Movement
        super().move(
            dx*speed,
            dy*speed,
        )
        # Energy consumption
        consumption = abs(dx*speed) + abs(dy*speed)
        self.state["energy"] = max(
            0,
            self.state["energy"]-consumption
        )
        self.state["energy_used"] += consumption

    def eat(self,energy):
        if self.state["alive"] == 0:
            return
        self.state["food_eaten"] += 1

        self.state["energy"] = min(
            10000,
            self.state["energy"] + energy
        )

    def breed(self):
        if self.state["alive"] == 0:
            return
        '''
        if self.state["age"] < 25:
            return None

        if self.state["hunger"] > 70:
            return None

        if self.state["energy"] < 50:
            return None

        self.state["parent"] = True

        return Mouse(self.rect.center, self.NS)
        '''
