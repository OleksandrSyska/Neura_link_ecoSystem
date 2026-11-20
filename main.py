import pygame as g
from random import randint 
from classes.Neural_Sytem3 import NN
import value_control.settings as SET
from classes.Animals.Mouse import Mouse
from classes.Back_Ground import BG
from classes.Sensor import Sensor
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
    mouses.append(Mouse((500,500),NN(24,3,48,2)))
    mouses[index].NS.generate_random_dna(SET.weight_range,SET.bias_range,2)

#test_subject_mouse_1 = Mouse((100,100),NN(24,3,48,2))
#test_subject_mouse_1.NS.generate_random_dna(SET.weight_range,SET.bias_range,2)
bg = BG(tiles,[trees,water],SET.SCW,SET.SCH)
sensor = Sensor(8)
clock = g.time.Clock()
while fl_running:
    for event in g.event.get():
        if event.type == g.KEYDOWN:
            if event.key == g.K_ESCAPE:
                fl_running = False

    

    '''
    test_subject_mouse_1.move(
        [randint(0, 1) * 8 for _ in range(8)],
        [randint(0, 1) * 8 for _ in range(8)],
        [randint(0, 1) * 8 for _ in range(8)]
    )
    test_subject_mouse_1.draw(sc)
    '''
    bg.draw(sc)
    for mouse in mouses:
        #mouse.move(
        #[randint(0, 1) * 8 for _ in range(8)],
        #[randint(0, 1) * 8 for _ in range(8)],
        #[randint(0, 1) * 8 for _ in range(8)]
        #)
        mouse.move(
            [randint(0, 1) * 8 for _ in range(8)],
            [randint(0, 1) * 8 for _ in range(8)],
            sensor.detect(mouse.get_pos(),mouses)
        )
        mouse.draw(sc)
    g.display.update()
    clock.tick(FPS)
exit()