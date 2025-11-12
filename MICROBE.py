import random
import graphics


def alien_microbe():  print("Alienus Circularis")

    width = 200
    height = 200

    petri_dish = Circle(150)
    petri_dish.set_color("purple")
    petri_dish.set_position(width / 2, height / 2)
    add(petri_dish)

    for i in range(100):
        b1 = Circle(10)
        b1.set_color("blue")
        random_num = random.randint(-100, 100)
        random_2 = random.randint(-100, 100)
        b1.set_position(random_num + width / 2, random_2 + height / 2)
        add(b1)


alien_microbe()