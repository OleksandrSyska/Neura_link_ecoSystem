from math import hypot
from pygame import Vector2
from random import randint
class Animal():
    def __init__(self,alive_image,dead_image,NS,SCW,SCH):
        self.alive_image = alive_image
        self.dead_image = dead_image
        self.image = self.alive_image
        self.SCW = SCW
        self.SCH = SCH
        self.starting_destination = (
            randint(16,self.SCW-16),
            randint(16,self.SCH-16)
            )
        self.pos = Vector2(self.starting_destination)
        self.rect = self.image.get_rect(center=self.pos)
        self.state = {
            "alive":1, # 0-1
            #"hunger":0, # 0-100 | REDUNDANT
            #"thirst":0, # 0-100 | NOT YET
            #"age":0, # 0-100; <25:baby ; >25: adult, can breed | NOT YET
            "fitness":0, # to detemine how well it was in generation
            #"parent":0, # 0/1; determine if this specie has bred | NOT YET
            "energy":10000, # 0-100; movement -E, food/water +E
            "energy_used":0,
            "food_eaten":0
        }
        self.stats = {
            "max_speed": 2,
            "max_health": 1,
            "vision": 100
        }
        self.NS = NS


    def draw(self, sc):
        self.rect.center = self.pos
        sc.blit(self.image, self.rect)

    def move(self,dx,dy):
        new_dx = self.pos.x + dx
        new_dy = self.pos.y + dy

        if new_dx > 16 and new_dx < self.SCW-16:
            self.pos.x = new_dx
        if new_dy > 16 and new_dy < self.SCH-16:
            self.pos.y = new_dy

    def breed(self):
        pass
    
    def eat(self):
        pass

    def get_rect(self):
        return self.rect

    def get_pos(self):
        return self.pos
    
    def set_pos(self,new_pos):
        self.pos = Vector2(new_pos)

    def get_stats(self):
        return self.stats
    
    def get_state(self):
        return self.state

    def reset(self):
        self.state = {
            "alive":1, # 0-1
            #"hunger":0, # 0-100 | REDUNDANT
            #"thirst":0, # 0-100 | NOT YET
            #"age":0, # 0-100; <25:baby ; >25: adult, can breed | NOT YET
            "fitness":0, # to detemine how well it was in generation
            #"parent":0, # 0/1; determine if this specie has bred | NOT YET
            "energy":10000, # 0-100; movement -E, food/water +E
            "energy_used":0,
            "food_eaten":0
        }
        self.starting_destination = (
            randint(16,self.SCW-16),
            randint(16,self.SCH-16)
        )
        self.pos = Vector2(self.starting_destination)
        self.image = self.alive_image

    def die(self):
        self.state["alive"] = 0
        self.image = self.dead_image

    def fitness_function(self):
        self.state["fitness"] = self.state["food_eaten"]*10 