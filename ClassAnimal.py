from abc import ABC, abstractmethod
class Animal(ABC):
    def move(self):
        pass

class Cat(Animal):
    def move(self):
        print("I can walk and jump")

class Dog(Animal):
    def move(self):
        print("I can bark")

class Snake(Animal):
    def move(self):
        print("I can crawl")

class Lion(Animal):
    def move(self):
        print("I can roar")

R = Cat()
R.move()

D = Dog()
D.move()

S = Snake()
S.move()

L = Lion()
L.move()