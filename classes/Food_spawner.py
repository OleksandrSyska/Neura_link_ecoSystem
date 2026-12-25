from random import randint
from classes.Food import Food

class Food_spawner():
    def __init__(self, width, height, max_food=100, energy_gain = 20):
        self.width = width
        self.height = height
        self.max_food = max_food
        self.energy_gain = energy_gain

        self.foods = []

    def spawn(self, amount=1):
        for _ in range(amount):
            if len(self.foods) >= self.max_food:
                break

            x = randint(10, self.width - 10)
            y = randint(10, self.height - 10)

            self.foods.append(Food((x, y)))

    def update(self):
        if len(self.foods) < self.max_food:
            self.spawn(1)

    def draw(self, sc):
        for food in self.foods:
            food.draw(sc)

    def remove(self, food):
        if food in self.foods:
            self.foods.remove(food)

    def get_energy(self, count = 1):
        return self.energy_gain * count

    def reset(self):
        self.foods.clear()
        self.spawn(50)