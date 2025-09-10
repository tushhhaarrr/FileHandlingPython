# class car:
#     wheels=4 #This is CLass Method
#     def __init__(self,name,color):
#         self.color=color #THESE METHODS ARE INSTANCE METHODS
#         self.name=name
# def show(self):
#     print("how are YOu brother")
# car1=car("Black","Fortuner")
# car2=car("red","ScorpioN")
# print(car1.wheels)
# print(car1.color)
# print(car1.name)    

# @classmethod
# def hello(cls):
#     print("How are you nigga")
#     @staticmethod
#     def static():
#         print("how are you>?")
        
# obj=car
# obj.color()
# class FactoryMumbai:  #superclass
#     a="I am an attribute inside factory"
#     def hello(self):
        
#         print("I am a method inside a factory")
# class FactoryRajasthan(FactoryMumbai):  #child class
#     pass
# obj=FactoryMumbai()
# print(obj.a)
# # obj2=FactoryRajasthan()
# print(obj2.hello())

# class animal:
#     a=223
#     def __init__(self,name):
#         self.name = name

#     def show(self):
#         print(f"Hello Your Name is {self.name}")

# class Human(animal):
#     def __init__(self, name,age):
#      super().__init__(name)
#      self.age=age
#     def show(self):
#         print(f"Hello Your Name is {self.name} and your age is {self.age}")


# animal1=animal("Lion")
# person1=Human("akarsh",21)
# person1.show()

##MUltiple inheritance

# class animal:
#     name1="lion"#attribute
    
# class Human:
#         name2="Harsh"
        
# class robots(animal,Human):
#     name3="Jarvis"

# obj=robots()
# print(obj.name1)

class Factory:
    