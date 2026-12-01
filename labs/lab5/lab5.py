# прокси

class File:
    def open(self):
        print("Файл открыт")


class FileProxy:
    def __init__(self, access):
        self.access = access
        self.file = File()

    def open(self):
        if self.access:
            self.file.open()
        else:
            print("Доступ запрещен")


file1 = FileProxy(True)
file1.open()

file2 = FileProxy(False)
file2.open()


# мост

class Red:
    def get_color(self):
        return "Красный"


class Blue:
    def get_color(self):
        return "Синий"


class Circle:
    def __init__(self, color):
        self.color = color

    def draw(self):
        print(self.color.get_color(), "круг")


class Square:
    def __init__(self, color):
        self.color = color

    def draw(self):
        print(self.color.get_color(), "квадрат")


circle = Circle(Red())
circle.draw()

square = Square(Blue())
square.draw()


# адаптер 

class OldCharger:
    def old_charge(self):
        print("Телефон заряжается")


class Adapter:
    def __init__(self, charger):
        self.charger = charger

    def charge(self):
        self.charger.old_charge()


charger = Adapter(OldCharger())
charger.charge()