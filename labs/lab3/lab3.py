class Settings:
    instance = None

    def __new__(cls):
        if cls.instance is None:
            cls.instance = super().__new__(cls)
        return cls.instance


a = Settings()
b = Settings()

print(a is b)


class Cat:
    def speak(self):
        print("Мяу")


class Dog:
    def speak(self):
        print("Гав")


class AnimalFactory:
    def create(self):
        raise NotImplementedError


class CatFactory(AnimalFactory):
    def create(self):
        return Cat()


class DogFactory(AnimalFactory):
    def create(self):
        return Dog()


cat = CatFactory().create()
dog = DogFactory().create()

cat.speak()
dog.speak()






class ClothesFactory:
    def create_top(self):
        raise NotImplementedError

    def create_shoes(self):
        raise NotImplementedError


class SummerFactory(ClothesFactory):
    def create_top(self):
        return "Футболка"

    def create_shoes(self):
        return "Сандалии"


class WinterFactory(ClothesFactory):
    def create_top(self):
        return "Куртка"

    def create_shoes(self):
        return "Ботинки"


summer = SummerFactory()
winter = WinterFactory()

print(summer.create_top(), summer.create_shoes())
print(winter.create_top(), winter.create_shoes())




class PizzaBuilder:
    def __init__(self):
        self.ingredients = []

    def add_cheese(self):
        self.ingredients.append("Сыр")

    def add_tomato(self):
        self.ingredients.append("Помидоры")

    def add_meat(self):
        self.ingredients.append("Мясо")

    def build(self):
        pizza = self.ingredients.copy()
        self.ingredients = []
        return pizza


builder = PizzaBuilder()

builder.add_cheese()
builder.add_tomato()
builder.add_meat()

pizza = builder.build()

print(pizza)
