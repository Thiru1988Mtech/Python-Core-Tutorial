"""Module 07 — Object-Oriented Python"""
from abc import ABC, abstractmethod

# ------------------------------------------------------ class / object / init
class Employee:
    company_name = "Acme Corp"          # class variable (shared)

    def __init__(self, name: str, salary: float):
        self.name = name                 # instance variable
        self.salary = salary

    def __str__(self):                    # dunder: powers print(employee)
        return f"{self.name} (${self.salary:,.2f}) @ {self.company_name}"

    def __eq__(self, other):               # dunder: powers ==
        return isinstance(other, Employee) and self.name == other.name


e1 = Employee("Asha", 60000)
e2 = Employee("Ravi", 72000)
print(e1, e2, e1 == e2)

# ------------------------------------------------------ inheritance / overriding
class Manager(Employee):
    def __init__(self, name: str, salary: float, team_size: int):
        super().__init__(name, salary)     # reuse parent's __init__
        self.team_size = team_size

    def __str__(self):                      # OVERRIDES Employee.__str__
        return f"{super().__str__()} manages {self.team_size} people"


m = Manager("Meera", 95000, 8)
print(m)

# ------------------------------------------------------ encapsulation
class BankAccount:
    def __init__(self, balance: float):
        self._balance = balance          # "protected" by convention
        self.__pin = "1234"                # "private" (name-mangled)

    def deposit(self, amount: float):
        if amount > 0:
            self._balance += amount

    @property
    def balance(self):                    # read-only view via @property
        return self._balance


acc = BankAccount(100)
acc.deposit(50)
print(acc.balance)          # 150 -- read via property, no direct write

# ------------------------------------------------------ abstraction + polymorphism
class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        ...


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


for shape in [Circle(3), Square(4)]:      # polymorphism: same call, different result
    print(f"{type(shape).__name__} area: {shape.area():.2f}")

# ------------------------------------------------------ composition
class Engine:
    def start(self):
        return "Engine roars to life"


class Car:
    def __init__(self):
        self.engine = Engine()            # Car HAS-A Engine (composition)

    def start(self):
        return self.engine.start()


print(Car().start())

# ------------------------------------------------------ classmethod / staticmethod
class Rectangle:
    def __init__(self, width, height):
        self.width, self.height = width, height

    @classmethod
    def square(cls, side):                 # alternate constructor
        return cls(side, side)

    @staticmethod
    def describe():
        return "A 4-sided polygon"


sq = Rectangle.square(5)
print(sq.width, sq.height, Rectangle.describe())
