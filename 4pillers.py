# # inheritence 
# class animal :
#     def __init__(self, name, breed):
#         self.name =  name
#         self.breed = breed
#     def display(self):
#         print(f"your animal name is '{self.name}' and its breeed name is '{self.breed}' ")
#     def overload(self, age, death_age) :
#         self.age = age
#         self.death_age = death_age
#         print (f"    your animal age is {self.age} and he will die at {self.death_age}")
    

# # animall = animal("dog", "german shephard")
# # animall.display()
# # animall.overload(30 , 32)

# class cat(animal):
#     def __init__(self,name,breed):
#         super().__init__(name, breed)
#     def display(self):
#         print(f"your cat name is '{self.name}' and cat's breeed name is '{self.breed}' ")
#     def overload(self, age, death_age, purchase_country) :
#         super().overload(age , death_age)
#         self.purchase_country = purchase_country
#         print (f"    your cat age is {self.age} and he will die at {self.death_age} and you purchased at {self.purchase_country}")
    

# # catt = cat("desi billi", "kali wali")
# # catt.display()
# # catt.overload(25 , 27 , "russia")



# class a :
#     def printt(self):
#         print("hello")
# class b (a):
#     def printt(self , name):
#         self.name = name
#         print("helloo" , name)



# encapsulation 

# class encapsulation :
#     def encapsule(self, name, age):
#         self.__name = name
#         self.__age = age
#     def get_display(self):
#         print (self.__name, self.__age)
#     def set_setter(self, name, age):
#         self.__name = name
#         self.__age = age
# capsule = encapsulation()
# capsule.set_setter("kushagra", 30)
# capsule.get_display()
# print(capsule.__name)
# capsule.__name = "mishra"
# print(capsule.__name)


# from abc import ABC, abstractmethod

# # 1. Base Class (Abstract) - Cannot be instantiated
# class MyAbstract(ABC):
#     @abstractmethod
#     def abstraction(self, name, age):
#         # Abstract methods can have logic, but subclasses MUST still override them.
#         self.name = name 
#         self.age = age
    
# # 2. Subclass (Concrete) - Must implement all abstract methods
# class MyConcrete(MyAbstract):
#     def __init__(self, name, age):
#         # We call the method here to initialize attributes
#         self.abstraction(name, age)

#     def abstraction(self, name, age):
#         # Implementing the abstract method is MANDATORY
#         # We can use super() to use the base class logic
#         super().abstraction(name, age)

#     def display(self):
#         print(f"Name: {self.name}, Age: {self.age}")

# # abstract = MyAbstract() # This would raise an error - show this to students!

# abstractt = MyConcrete("kushagra", 30)
# abstractt.display()




from abc import ABC , abstractmethod

class abstract (ABC):
    @abstractmethod
    def abstraction(self, name, age):
        self.name = name
        self.age = age

class override(abstract):
    def __init__(self, name, age):
        self.abstraction(name, age)
    def overridation (self, name, age):
        super().abstraction(name, age)
    def display(self):
        print(self.name, self.age)

override_object = override("kushagra", 110)
# override_object.overridation("kushagra", 110)
override_object.display()

