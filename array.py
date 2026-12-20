class Human:
    counter = 0

    def __init__(self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
        Human.counter += 1

    def die(self):
        Human.counter -= 1

    def Get_age(self):
        return ("The " + self.name + "'s age is " + str(self.age))


class Student(Human):
    pass