from math import hypot
from pygame import Vector2
class Animal():
    def __init__(self,image,starting_destination,NS,SCW,SCH):
        self.image = image
        self.starting_destination = starting_destination
        self.pos = Vector2(self.starting_destination)
        self.rect = self.image.get_rect(center=self.pos)
        self.SCW = SCW
        self.SCH = SCH
        self.state = {
            "health":0, # 0-1
            "hunger":0, # 0-100
            "thirst":0, # 0-100
            "age":0, # 0-100; <25:baby ; >25: adult, can breed
            "fitness":0, # to detemine how well it was in generation
            "parent":0, # 0/1; determine if this specie has bred
            "energy":1000, # 0-100; movement -E, food/water +E
            "fitness":0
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
        #print(f"dx: {dx} ; dy: {dy}")
        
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
        "health":0, # 0-1
        "hunger":0, # 0-100
        "thirst":0, # 0-100
        "age":0, # 0-100; <25:baby ; >25: adult, can breed
        "fitness":0, # to detemine how well it was in generation
        "parent":0, # 0/1; determine if this specie has bred
        "energy":1000, # 0-100; movement -E, food/water +E
        "fitness":0
        }
        self.pos = Vector2(self.starting_destination)