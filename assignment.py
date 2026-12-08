# You can remove 'pass' if you written code in the method
# Each exercise is a separate class. Write each class under its comment.


# Exercise 1
class Pet:
    def __init__(self, pName, pAnimal, pAge):
        self.Name = pName
        self.Animal = pAnimal
        self.Age = pAge
        pass


# Exercise 2
class Rectangle:
    def __init__(self, pWidth, pHeight):
        self.__width = pWidth
        self.__height = pHeight

    def Area(self):
        return self.__width * self.__height

    def Perimeter(self):
        return (self.__width + self.__height) * 2
        pass



# Exercise 3
class Counter:
    def __init__(self):
        pass


# Exercise 4
class Student:
    def __init__(self, pName, pScore):
        pass


# Exercise 5
class BankAccount:
    def __init__(self, pOwner):
        pass
