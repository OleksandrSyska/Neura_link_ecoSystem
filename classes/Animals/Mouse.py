from classes.Animals.Animal import Animal
import pygame as g
import random
from math import hypot

class Mouse(Animal):
    def __init__(self, starting_destination, NS):
        image = g.image.load(
            "src/Animals/mouse_gpt_alpha3.png"
        ).convert_alpha()

        super().__init__(image, starting_destination, NS)

        self.species = "mouse"

        self.stats = {
            "max_speed": 2,
            "max_health": 1,
            "vision": 100
        }

        self.state["health"] = self.stats["max_health"]

    def move(self,food_input_raw,predator_input_raw,mate_input_raw):
        if self.state["energy"] <= 0:
            return
        dx = dy = 0
        
        """ old version
        food_input = []
        predator_input = []
        mate_input = []
        for food in food_input_raw:
            food_input.append(food/100)
        for predator in predator_input_raw:
            predator_input.append(predator/100)
        for mate in mate_input_raw:
            mate_input.append(mate/100)
        """
        inputs = [
            x / 100
            for group in (
                food_input_raw,
                predator_input_raw,
                mate_input_raw
            )
            for x in group
        ]
        
        output = self.NS.predict(inputs)
        dx, dy = output
        length = hypot(dx, dy)

        if length > 1:
            dx /= length
            dy /= length

    
        # Movement
        super().move(
            dx * self.stats["max_speed"],
            dy * self.stats["max_speed"]
        )

        # Energy consumption
        self.state["energy"] = max( #FIXME 1
            0,
            self.state["energy"] - 0.1
        )

        

    def eat(self):
        self.state["hunger"] = max(
            0,
            self.state["hunger"] - 30 #FIXME 1
        )

        self.state["energy"] = min(
            100,
            self.state["energy"] + 20 #FIXME 1
        )

    def breed(self):
        pass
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
    