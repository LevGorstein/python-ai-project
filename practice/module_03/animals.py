class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Cat(Animal):
    def speak(self):
        return "Meow"


class Dog(Animal):
    def __init__(self, name, tricks):
        super().__init__(name)
        self.tricks = tricks

    def speak(self):
        return "Woof"


luna = Cat("Luna")
rex = Dog("Rex", ["sit", "shake"])

for animal in [luna, rex]:
    print(f"{animal.name} says:", animal.speak())

print("\nRex's tricks:", rex.tricks)
print("Rex is an Animal:", isinstance(rex, Animal))