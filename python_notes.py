class Dog:
    species = "Canine" #class attribute
    def __init__(self,name,age):
        self.name=name #instance attribute
        self.age=age #instance attribute

# self parameter is a reference to the current instance of the class. 
# It allows us to access the attributes and methods of the object.

#__init__ method is the constructor in Python, automatically called when a new object is created.
#It initializes the attributes of the class.

#Types of Inheritance:

#    Single Inheritance: A child class inherits from a single parent class.
#    Multiple Inheritance: A child class inherits from more than one parent class.
#    Multilevel Inheritance: A child class inherits from a parent class, which in turn inherits from another class.
#    Hierarchical Inheritance: Multiple child classes inherit from a single parent class.
#    Hybrid Inheritance: A combination of two or more types of inheritance.

# Single Inheritance
class Dog:
    def __init__(self, name):
        self.name = name

    def display_name(self):
        print(f"Dog's Name: {self.name}")

class Labrador(Dog):  # Single Inheritance
    def sound(self):
        print("Labrador woofs")

# Multilevel Inheritance
class GuideDog(Labrador):  # Multilevel Inheritance
    def guide(self):
        print(f"{self.name}Guides the way!")

# Multiple Inheritance
class Friendly:
    def greet(self):
        print("Friendly!")

class GoldenRetriever(Dog, Friendly):  # Multiple Inheritance
    def sound(self):
        print("Golden Retriever Barks")

# Example Usage
lab = Labrador("Buddy")
lab.display_name()
lab.sound()

guide_dog = GuideDog("Max")
guide_dog.display_name()
guide_dog.guide()

retriever = GoldenRetriever("Charlie")
retriever.display_name()
retriever.greet()
retriever.sound()

#Types of Polymorphism
#
# Compile-Time Polymorphism: This type of polymorphism is determined during the compilation of the program.
# It allows methods or operators with the same name to behave differently based on their input parameters or usage.
# It is commonly referred to as method or operator overloading.
# Run-Time Polymorphism: This type of polymorphism is determined during the execution of the program. 
# It occurs when a subclass provides a specific implementation for a method already defined in its parent class, commonly known as method overriding.

# Parent Class
class Dog:
    def sound(self):
        print("dog sound")  # Default implementation

# Run-Time Polymorphism: Method Overriding
class Labrador(Dog):
    def sound(self):
        print("Labrador woofs")  # Overriding parent method

class Beagle(Dog):
    def sound(self):
        print("Beagle Barks")  # Overriding parent method

# Compile-Time Polymorphism: Method Overloading Mimic
class Calculator:
    def add(self, a, b=0, c=0):
        return a + b + c  # Supports multiple ways to call add()

# Run-Time Polymorphism
dogs = [Dog(), Labrador(), Beagle()]
for dog in dogs:
    dog.sound()  # Calls the appropriate method based on the object type


# Compile-Time Polymorphism (Mimicked using default arguments)
calc = Calculator()
print(calc.add(5, 10))  # Two arguments
print(calc.add(5, 10, 15))  # Three arguments

#Explanation:

#1. Run-Time Polymorphism:

# Demonstrated using method overriding in the Dog class and its subclasses (Labrador and Beagle).
# The correct sound method is invoked at runtime based on the actual type of the object in the list.

#2. Compile-Time Polymorphism:

# Python does not natively support method overloading. Instead, we use a single method (add) with default arguments to handle varying numbers of parameters.
# Different behaviors (adding two or three numbers) are achieved based on how the method is called.

#Python Encapsulation

#Encapsulation is the bundling of data (attributes) and methods (functions) within a class, restricting access to some components to control interactions.

#A class is an example of encapsulation as it encapsulates all the data that is member functions, variables, etc.
#Types of Encapsulation:

#    Public Members: Accessible from anywhere.
#    Protected Members: Accessible within the class and its subclasses.
#    Private Members: Accessible only within the class.

class Dog:
    def __init__(self, name, breed, age):
        self.name = name  # Public attribute
        self._breed = breed  # Protected attribute
        self.__age = age  # Private attribute

    # Public method
    def get_info(self):
        return f"Name: {self.name}, Breed: {self._breed}, Age: {self.__age}"

    # Getter and Setter for private attribute
    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age!")

# Example Usage
dog = Dog("Buddy", "Labrador", 3)

# Accessing public member
print(dog.name)  # Accessible

# Accessing protected member
print(dog._breed)  # Accessible but discouraged outside the class

# Accessing private member using getter
print(dog.get_age())

# Modifying private member using setter
dog.set_age(5)
print(dog.get_info())

#What is a Static Method in Python?

#A static method is a method inside a class that doesn’t take self (instance) or cls (class) as the first argument.
#It behaves just like a normal function but lives inside the class for organization / logical grouping.

#You define it with the @staticmethod decorator.

class MyClass:
    @staticmethod
    def greet(name):
        return f"Hello, {name}"

print(MyClass.greet("Paras"))   # ✅ call without creating object

obj = MyClass()
print(obj.greet("Asija"))       # ✅ can also call with object

#| Modifier / Keyword | How in Python?     | Notes                                        |
#| ------------------ | ------------------ | -------------------------------------------- |
#| **Public**         | default            | Everything is public unless marked otherwise |
#| **Protected**      | `_var`             | Just a convention, not enforced              |
#| **Private**        | `__var`            | Name mangling (`_ClassName__var`)            |
#| **Static**         | `@staticmethod`    | No `self`, like Java static methods          |
#| **Class Method**   | `@classmethod`     | Uses `cls`                                   |
#| **Global**         | `global` keyword   | For modifying module-level variable          |
#| **Nonlocal**       | `nonlocal` keyword | For enclosing scope variable                 |


#🔹 Step 1: __new__ is called
#Python first calls NewClass.__new__().
#This method is responsible for actually creating the object (allocating memory).
#If __new__ does not return an instance of the class, then no object is created.
#In that case, __init__ will never be called.
#🔹 Step 2: __init__ is called
#If __new__ successfully returns an instance of the class, Python then calls __init__ on that object.
#This initializes attributes (like setting self.name, etc.).

#When do we actually use __new__?

#Normally, you don’t need to touch __new__.
#Python already has a default __new__ that just creates an object of your class and passes it to __init__.

#But sometimes, you want to control or modify the creation process itself.
#That’s where __new__ comes in.

#| Method Type   | First Arg | Can Access Instance? | Can Access Class? | Use Case                      |
#| ------------- | --------- | -------------------- | ----------------- | ----------------------------- |
#| Instance      | `self`    | ✅ Yes                | ✅ Yes             | Work with object’s attributes |
#| Class Method  | `cls`     | ❌ No                 | ✅ Yes             | Work with class-level data    |
#| Static Method | none      | ❌ No                 | ❌ No              | Utility/helper functions      |

#| Modifier / Keyword | How in Python?     | Notes                                        |
#| ------------------ | ------------------ | -------------------------------------------- |
#| **Public**         | default            | Everything is public unless marked otherwise |
#| **Protected**      | `_var`             | Just a convention, not enforced              |
#| **Private**        | `__var`            | Name mangling (`_ClassName__var`)            |
#| **Static**         | `@staticmethod`    | No `self`, like Java static methods          |
#| **Class Method**   | `@classmethod`     | Uses `cls`                                   |
#| **Global**         | `global` keyword   | For modifying module-level variable          |
#| **Nonlocal**       | `nonlocal` keyword | For enclosing scope variable                 |

def myfunc1():
  x = "Jane"
  def myfunc2():
    nonlocal x
    x = "hello"
  myfunc2()
  return x

print(myfunc1()) 
x = 300
def myfunc():
  global x
  x = 200
myfunc()
print(x) 

class Parent:
    def __init__(self, name):
        self.name = name
        print("Parent init called")

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # call Parent __init__
        self.age = age
        print("Child init called")

#Call the parent class’s methods (__init__, or others).
#Ensure that multiple inheritance works properly (via MRO – Method Resolution Order).
c = Child("Paras", 22)
print(c.name, c.age)

#list method
#| **Method**  | **Description**                                                              |
#| ----------- | ---------------------------------------------------------------------------- |
#| `append()`  | Adds an element at the end of the list                                       |
#| `clear()`   | Removes all the elements from the list                                       |
#| `copy()`    | Returns a copy of the list                                                   |
#| `count()`   | Returns the number of elements with the specified value                      |
#| `extend()`  | Adds the elements of a list (or any iterable) to the end of the current list |
#| `index()`   | Returns the index of the first element with the specified value              |
#| `insert()`  | Adds an element at the specified position                                    |
#| `pop()`     | Removes the element at the specified position                                |
#| `remove()`  | Removes the item with the specified value                                    |
#| `reverse()` | Reverses the order of the list                                               |
#| `sort()`    | Sorts the list                                                               |

#tuples
#thistuple = ("apple", "banana", "cherry")
#print(thistuple)

try:
  print(x)
except:
  print("Something went wrong")
finally:
  print("The 'try except' is finished") 

try:
  print("Hello")
except:
  print("Something went wrong")
else:
  print("Nothing went wrong") 

try:
  print(x)
except NameError:
  print("Variable x is not defined")
except:
  print("Something else went wrong") 