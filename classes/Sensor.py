from classes.Math_Logic import Math_Logic as m
class Sensor():
    def __init__(self,inputs_count):
        self.IC = inputs_count
    def detect(self,self_destination,object_list):
        print(type(object_list))

        
        output = []
        max_vision = 100
        for object in object_list:
            dx = self_destination[0] - object.get_pos()[0]
            dy = self_destination[1] - object.get_pos()[1]
            d = m.pythagor(dx,dy)
            output.append(100*max(0, 1-d/max_vision))
        return output
#TODO FROM GPT
    def detect_food(self, foods):
        sensor = [0] * 8
        vision = self.stats["vision"]

        for food in foods:
            dx = food.rect.centerx - self.rect.centerx
            dy = food.rect.centery - self.rect.centery

            distance = m.pythagor(dx, dy)

            if distance > vision:
                continue

            intensity = int(100 * (1 - distance / vision))

            angle = degrees(atan2(dy, dx))
            sector = round((angle + 90) / 45) % 8

            # Only keep the strongest signal
            if intensity > sensor[sector]:
                sensor[sector] = intensity

        return sensor