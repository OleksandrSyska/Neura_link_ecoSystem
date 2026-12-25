from math import hypot, degrees, atan2
class Sensor():
    def __init__(self,inputs_count):
        self.IC = inputs_count
    def detect(self,self_destination,object_list): # old version
        print(type(object_list))


        output = []
        max_vision = 100
        for object in object_list:
            dx = self_destination[0] - object.get_pos().x
            dy = self_destination[1] - object.get_pos().y
            d = hypot(dx,dy)
            output.append(100*max(0, 1-d/max_vision))
        return output
    
    def detect_object(self, self_pos, objects, max_vision):
        sensor = [0.0] * 8

        for object in objects:
            dx = object.get_pos().x - self_pos.x
            dy = object.get_pos().y - self_pos.y

            distance = hypot(dx, dy)

            if distance > max_vision:
                continue

            #intensity = int(100 * (1 - distance / max_vision))
            intensity = 1 - distance / max_vision # GPT VEERS
            angle = degrees(atan2(dy, dx))
            #sector = round((angle + 90) / 45) % 8 # determine the sector
            sector = int((angle + 112.5) // 45) % 8 # GPT VEERS
            sensor[sector] = max(sensor[sector], intensity)

        return sensor