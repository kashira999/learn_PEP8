class Animal:
    def __init__(self, name, age, weight):
        self.name = name
        self.age = age
        self.weight = weight

    def eat(self, food):
        self.weight += food
        return self.weight

    def print_info(self):
        print(f"{self.name} is {self.age} years old. He is {self.weight} kg.")

class Cat(Animal):
    def __init__(self, name, age, weight, owner):
        super().__init__(name, age, weight)
        self.owner = owner

    def meow(self, sound):
        print(f"{self.name} says: {sound}")

    def breathe(self):
        print(f"{self.name} is breathing")

    def sleep(self):
        print(f"{self.name} is sleeping")