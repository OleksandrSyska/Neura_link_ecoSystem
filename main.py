# IMPORTS
import pygame as g
from random import sample 
from classes.Neural_Sytem3 import NN
import value_control.settings as SET
from classes.Animals.Mouse import Mouse
from classes.Sensor import Sensor
from classes.Back_Ground import BG
from classes.Food_spawner import Food_spawner
from classes.Select_sort import Select_sort
# CONSTANTS/FLAGS
FPS = 60
fl_running = True
# INITS
g.init()
if SET.fl_FULLSCREEN:
    sc = g.display.set_mode((SET.SCW, SET.SCH)) # init. display
else:
    sc = g.display.set_mode((SET.SCW, SET.SCH)) # init. display

auto_generation = g.USEREVENT +1
g.time.set_timer(auto_generation,SET.auto_gen_time)
# OBJECTS
tiles = [
    g.image.load('src/bg/grass/grass1.png'),
    g.image.load('src/bg/grass/grass2.png'),
    g.image.load('src/bg/grass/grass3.png'),
    g.image.load('src/bg/grass/grass4.png')
]
trees = [
    g.image.load('src/bg/tree/Btree1.png').convert_alpha(),
    g.image.load('src/bg/tree/Btree2.png').convert_alpha(),
    g.image.load('src/bg/tree/Btree3.png').convert_alpha(),
    g.image.load('src/bg/tree/Btree4.png').convert_alpha()
]
water = [
    g.image.load('src/bg/water/water1.png').convert_alpha(),
    g.image.load('src/bg/water/water2.png').convert_alpha(),
    g.image.load('src/bg/water/water3.png').convert_alpha(),
    g.image.load('src/bg/water/water4.png').convert_alpha()
]
mouses = []
for index in range(SET.count):
    mouses.append(Mouse(NN(8,3,48,3),SET.SCW,SET.SCH))
    mouses[index].NS.generate_random_dna(SET.weight_range,SET.bias_range,2)

#test_subject_mouse_1 = Mouse(NN(8,3,48,3),SET.SCW,SET.SCH)
#test_subject_mouse_1.NS.generate_random_dna(SET.weight_range,SET.bias_range,2)

# OTHER TOOLS
bg = BG(tiles,[trees,water],SET.SCW,SET.SCH)
food_spawner = Food_spawner(SET.SCW, SET.SCH, max_food=100)
food_spawner.spawn(50)
sensor = Sensor(8)
clock = g.time.Clock()

# FUNCTIONS
def mutate():
    global mouses

    for mouse in mouses:
        mouse.fitness_function()
    
    if SET.cross:
        mouses = Select_sort(mouses,5)
        parents = mouses[:5]
        offspring = mouses[5:]
        for mouse in offspring:
            parent1, parent2 = sample(parents, 2)
            mouse.NS.cross_mutation(
                parent1.NS.get_dna(),
                parent2.NS.get_dna()
            )
            mouse.NS.mutate(
                SET.min_weight_mutation,
                SET.max_weight_mutation,
                SET.weight_mutation_range,
                SET.min_bias_mutation,
                SET.max_bias_mutation,
                SET.bias_mutation_range,
                SET.round_range
            )

        for mouse in mouses:
            mouse.reset()

    else:
        mouses = Select_sort(mouses,1)
        best_dna = mouses[0].NS.get_dna()
        for mouse in mouses:
            if mouse == mouses[0]:
                continue
            mouse.NS.input_dna(best_dna)
            mouse.NS.mutate(
                SET.min_weight_mutation,
                SET.max_weight_mutation,
                SET.weight_mutation_range,
                SET.min_bias_mutation,
                SET.max_bias_mutation,
                SET.bias_mutation_range,
                SET.round_range
            )
        for mouse in mouses:
            mouse.reset()
        food_spawner.reset()

# MAIN CYCLE
while fl_running:
    for event in g.event.get():
        if event.type == g.KEYDOWN:
            if event.key == g.K_ESCAPE: # EXIT
                fl_running = False
            if event.key == g.K_SPACE: # MANUAL MUTATION
                mutate()

        if event.type == auto_generation: # AUTO MUTATION
            mutate()
    # DRAWING SECTION + CALCULATIONS
    bg.draw(sc)
    food_spawner.update()
    food_spawner.draw(sc)

    """ manual mouse
    test_subject_mouse_1.move(
        sensor.detect_object(test_subject_mouse_1.get_pos(), food_spawner.foods, test_subject_mouse_1.get_stats()["vision"]) # food
    )
    for food in food_spawner.foods:
        if test_subject_mouse_1.get_rect().colliderect(food):
            test_subject_mouse_1.eat(food_spawner.get_energy())
            food_spawner.remove(food)
    test_subject_mouse_1.draw(sc)
    print(test_subject_mouse_1.get_state()["energy"])
    """ 

    for mouse in mouses:
        mouse.move(
        sensor.detect_object(mouse.get_pos(), food_spawner.foods, mouse.get_stats()["vision"]) # food
        )
        for food in food_spawner.foods:
            if mouse.get_rect().colliderect(food):
                mouse.eat(food_spawner.get_energy())
                food_spawner.remove(food)
        mouse.draw(sc)
    g.display.update()
    clock.tick(FPS)

import csv

generation = 0
with open("logs/simulation_data.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Generation",
        "Mouse",
        "Fitness",
        "Food eaten",
        "Energy",
        "Energy used"
    ])

with open("logs/simulation_data.csv", "a", newline="") as file:
    writer = csv.writer(file)
    for i, mouse in enumerate(mouses):
        writer.writerow([
            generation,
            i,
            mouse.state["fitness"],
            mouse.state["food_eaten"],
            mouse.state["energy"],
            mouse.state["energy_used"]
        ])

exit()