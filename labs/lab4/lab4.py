# стратегия

class Cat:
    def speak(self):
        print("Мяу")


class Dog:
    def speak(self):
        print("Гав")


class Animal:
    def __init__(self, strategy):
        self.strategy = strategy

    def speak(self):
        self.strategy.speak()


animal = Animal(Cat())
animal.speak()

animal.strategy = Dog()
animal.speak()


# цепочка обязанностей

class Teacher:
    def __init__(self, next_handler):
        self.next_handler = next_handler

    def handle(self, request):
        if request == "Оценка":
            print("Вопрос решает преподаватель")
        else:
            self.next_handler.handle(request)


class Dean:
    def handle(self, request):
        if request == "Отчисление":
            print("Вопрос решает декан")
        else:
            print("Вопрос не решен")


dean = Dean()
teacher = Teacher(dean)

teacher.handle("Оценка")
teacher.handle("Отчисление")


# итератор 

class Numbers:
    def __init__(self, numbers):
        self.numbers = numbers
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.numbers):
            raise StopIteration

        number = self.numbers[self.index]
        self.index += 1
        return number


numbers = Numbers([1, 2, 3])

for number in numbers:
    print(number)