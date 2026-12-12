class Animal():
    def __init__(self,image,starting_destination,NS,SCW,SCH):
        self.image = image
        self.rect = self.image.get_rect()
        self.starting_destination = starting_destination
        self.rect.center = self.starting_destination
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


    def draw(self,sc):
        sc.blit(self.image,self.rect)

    def move(self,dx,dy):
        new_dx = self.rect.centerx + dx
        new_dy = self.rect.centery + dy
        if new_dx > 16 and new_dx < self.SCW-16:
            self.rect.centerx = new_dx
        if new_dy > 16 and new_dy < self.SCH-16:
            self.rect.centery = new_dy

    def breed(self):
        pass
    
    def eat(self):
        pass

    def get_pos(self):
        return self.rect
    
    def set_pos(self,new_pos):
        self.rect.center = new_pos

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
        self.rect.center = self.starting_destination