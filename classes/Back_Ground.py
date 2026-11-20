
from pygame import Surface as SURF
from random import randint, uniform, choice

from classes.colors import WHITE


class BG():
    def __init__(self, tiles, objects, SCW, SCH):
        self.tiles = tiles
        self.trees = objects[0]
        self.water = objects[1]

        self.tile_size = 16
        self.cols = SCW // self.tile_size
        self.rows = SCH // self.tile_size

        self.background = SURF((SCW, SCH))

        # 1. Generování trávy
        self.generate_grass()

        # 2. Generování jezer
        self.water_tiles = set()
        self.generate_lakes(2)

        # 3. Generowanie stromů
        self.generate_trees()

    def generate_grass(self):
        for x in range(self.cols):
            for y in range(self.rows):
                self.background.blit(
                    choice(self.tiles),
                    (x * self.tile_size, y * self.tile_size)
                )

    def generate_lakes(self, lake_count):
        for _ in range(lake_count):

            center_x = randint(0, self.cols - 1)
            center_y = randint(0, self.rows - 1)

            radius_x = randint(5, 10)
            radius_y = randint(4, 8)

            # Procházíme pouze okolí jezera
            for x in range(
                max(0, center_x - radius_x - 2),
                min(self.cols, center_x + radius_x + 3)
            ):
                for y in range(
                    max(0, center_y - radius_y - 2),
                    min(self.rows, center_y + radius_y + 3)
                ):

                    dx = (x - center_x) / radius_x
                    dy = (y - center_y) / radius_y

                    distance = (dx ** 2 + dy ** 2) ** 0.5

                    # Náhodná deformace okraje
                    edge = uniform(0.82, 1.18)

                    if distance <= edge:
                        self.water_tiles.add((x, y))

        # Vykreslení vody
        for x, y in self.water_tiles:
            self.background.blit(
                choice(self.water),
                (x * self.tile_size, y * self.tile_size)
            )


    
    def generate_trees(self):
        tree_width = 2
        tree_height = 2

        for x in range(self.cols):
            for y in range(self.rows):

                # Kontrola všech dlaždic pod stromem
                blocked = False

                for dx in range(tree_width):
                    for dy in range(tree_height):
                        if (x + dx, y + dy) in self.water_tiles:
                            blocked = True
                            break

                    if blocked:
                        break

                if blocked:
                    continue

                if randint(1, 15) == 10:
                    image = choice(self.trees).copy()
                    image.set_colorkey(WHITE)

                    self.background.blit(
                        image,
                        (x * self.tile_size, y * self.tile_size)
                    )


    def draw(self, sc):
        sc.blit(self.background, (0, 0))
