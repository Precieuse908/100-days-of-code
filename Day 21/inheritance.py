class Animal:

    def __init__(self):
        self.num_eyes = 2

    def breathe(self):
        print("Inhale, exhale")

class Fish(Animal):
    def __init__(self):
        super().__init__() # refers to the parent class "Animal"

    def breathe(self):
        super().breathe()
        print("Doing this in water")

    def swim(self):
        print("Moving in water")


nemo = Fish()

nemo.swim()
nemo.breathe()
print(nemo.num_eyes)
