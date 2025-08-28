class bmw:
    def sound(self):
        print("Purr")

class ferrari:
    def sound(self):
        print("Vroom")

class mustang:
    def sound(self):
        print("Rumble")

for car in [bmw(), ferrari(), mustang()]:
    print(car.sound())