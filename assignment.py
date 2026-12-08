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
        self.Width = pWidth
        self.Height = pHeight

    def Area(self):
        return self.Width * self.Height

    def Perimeter(self):
        return (self.Width + self.Height) * 2
        pass


# Exercise 3
class Counter:
    def __init__(self):
        self.Count=0
    def Increase(self):
        self.Count+=1
    def Decrease(self):
        if self.Count>0:
            self.Count-=1
    def Reset(self):
        self.Count=0
        pass


# Exercise 4
class Student:
    def __init__(self, pName, pScore):
        pass


# Exercise 5
class BankAccount:
    def __init__(self, pOwner):
        pass
