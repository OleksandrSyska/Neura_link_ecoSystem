import pygame as g
from random import randint 
from classes.Neural_Sytem3 import NN
import value_control.settings as SET
from classes.Animals.Mouse import Mouse
from classes.Sensor import Sensor
from classes.Back_Ground import BG
from classes.Food_spawner import Food_spawner
from classes.Sensor import Sensor
from classes.Select_sort import Select_sort
FPS = 60
fl_running = True
g.init()
sc = g.display.set_mode((SET.SCW, SET.SCH)) # init. display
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
    mouses.append(Mouse((500,500),NN(8,3,48,2),SET.SCW,SET.SCH))
    mouses[index].NS.generate_random_dna(SET.weight_range,SET.bias_range,2)

#test_subject_mouse_1 = Mouse((100,100),NN(24,3,48,2))
#test_subject_mouse_1.NS.generate_random_dna(SET.weight_range,SET.bias_range,2)
bg = BG(tiles,[trees,water],SET.SCW,SET.SCH)
food_spawner = Food_spawner(SET.SCW, SET.SCH, max_food=100)
food_spawner.spawn(50)
sensor = Sensor(8)
clock = g.time.Clock()
while fl_running:
    for event in g.event.get():
        if event.type == g.KEYDOWN:
            if event.key == g.K_ESCAPE:
                fl_running = False
            if event.key == g.K_SPACE:
                #TODO cross DNA
                #mouses = Select_sort(mouses,5)
    
                mouses = Select_sort(mouses,1)
                best_dna = mouses[0]
                for mouse in mouses:
                    if mouse == mouses[0]:
                        continue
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


                '''
                best_indexes = []
                best_fitness = 0
                for i in range(len(mouses)):                 
                    if mouses[i].state["fitness"] > best_fitness:
                        best_indexes.clear()
                        best_indexes.append(i)
                        best_fitness = mouses[i].state["fitness"]
                    elif mouses[i].state["fitness"] == best_fitness:
                        best_indexes.append(i)

                temp = mouses.copy()
                for i in range(len(mouses)):
                    if i not in best_indexes:
                        temp.remove(mouses[i])
                mouses = temp.copy()
                '''



    '''
    test_subject_mouse_1.move(
        [randint(-100, 100) for _ in range(8)],
        [randint(-100, 100) for _ in range(8)],
        [randint(-100, 100) for _ in range(8)]
    )
    test_subject_mouse_1.draw(sc)
    '''
    bg.draw(sc)
    food_spawner.update()
    food_spawner.draw(sc)
    for mouse in mouses:
        #mouse.move(
        #[randint(0, 1) * 8 for _ in range(8)],
        #[randint(0, 1) * 8 for _ in range(8)],
        #[randint(0, 1) * 8 for _ in range(8)]
        #)
        mouse.move(
        sensor.detect_object(mouse.get_pos(), food_spawner.foods, mouse.get_stats()["vision"]), # food
        )
        for food in food_spawner.foods:
            if mouse.get_pos().colliderect(food):
                mouse.eat(10)
                food_spawner.remove(food)
        mouse.draw(sc)
    g.display.update()
    clock.tick(FPS)
exit()