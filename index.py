# 🎓 OOP BASICS - BUILD YOUR UNDERSTANDING

# ============================================================================
# LEVEL 1: Understanding Classes vs Objects
# ============================================================================

# Think of a class as a COOKIE CUTTER (blueprint)
# Think of objects as the ACTUAL COOKIES you make

# TODO 1: Create a simple Person class
# It should store: name and age
# Use __init__ to set these when creating a person

class Person:
    def __init__(self, name, age):
        # self.name means "THIS person's name"
        # self.age means "THIS person's age"
        self.name = name 
        self.age = age

# TODO 2: Create two Person objects
person1 = Person("S", 65)  # Create a Person with your name and age
person2 = Person("Bob", 54)  # Create another Person with different name/age

# TODO 3: Print both people's names
# HINT: person1.name

print(person1.name)

print(person2.name)

print("\n" + "="*50)


# ============================================================================
# LEVEL 2: Understanding self
# ============================================================================

# self = "this specific object"
# When you call person1.some_method(), self refers to person1
# When you call person2.some_method(), self refers to person2

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    
    def bark(self): 
        print(self.name + " says woof!")
    
    # TODO 4: Add a method called bark() that prints the dog's name + "says woof!"
    # HINT: Use self.name to access THIS dog's name
    

# TODO 5: Create two dogs and make them both bark
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "Beagle")

# Call bark on both - notice how self changes for each
Dog.bark(dog1);
Dog.bark(dog2);

print("\n" + "="*50)


# ============================================================================
# LEVEL 3: Why store data in __init__?
# ============================================================================

# __init__ runs ONCE when you create the object
# It saves data so you don't have to pass it every time

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
    # TODO 6: Add a method deposit(amount) that adds to self.balance
    
    def deposit(self, amount): 
        self.balance = self.balance + amount
    
    # TODO 7: Add a method show_balance() that prints owner and balance
    def show_balance(self): 
        print(f"The owner is {self.owner} and balance is {self.balance}")


# TODO 8: Create an account, deposit money, show balance
account = BankAccount("Alice", 100)

BankAccount.deposit(account, 50)
BankAccount.show_balance(account)
# Deposit 50
# Show balance


print("\n" + "="*50)


# ============================================================================
# LEVEL 4: The Cookie Cutter Analogy
# ============================================================================

# Class = Cookie Cutter (the template/blueprint)
# Object = The actual cookie you make

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    
    def describe(self):
        print(f"{self.year} {self.make} {self.model}")


# TODO 9: Create 3 different car objects using the SAME class
car1 = Car("Toyota", "Camry", 1997)  # Your dream car
car2 = Car("BMW", "x8", 2005)  # Your friend's car
car3 = Car("Audi", "i32", 2023)  # A random car

# Print descriptions of all 3
car1.describe()
car2.describe()
car3.describe()


print("\n" + "="*50)


# ============================================================================
# LEVEL 5: Methods vs Functions
# ============================================================================

# Function: stands alone
def regular_function(x):
    return x * 2

# Method: belongs to a class, uses self to access object data
class Calculator:
    def __init__(self, name):
        self.name = name
    
    # TODO 10: Add a method double(number) that returns number * 2
    # Also print f"{self.name} is doubling {number}"
    def double(self, number): 
        print(f"{self.name} is doubling {number}")
        return number * 2


# TODO 11: Create a calculator and use its double method
calc = Calculator("MyCalc")
# Call double with some number
calc.double(54)


print("\n" + "="*50)


# ============================================================================
# LEVEL 6: Why use self?
# ============================================================================

# Compare these two:

class Student:
    def __init__(self, name, grade):
        self.name = name  # Stored in the object
        self.grade = grade
    
    # Method 1: Uses self (can access stored data)
    def print_info(self):
        print(f"{self.name} has grade {self.grade}")
    
    # Method 2: Needs parameters every time (annoying!)
    def print_info_bad(self, name, grade):
        print(f"{name} has grade {grade}")


student = Student("Bob", 85)

# Good way: data already stored
student.print_info()

# Bad way: have to pass data again even though it's already in the object
student.print_info_bad("Bob", 85)

# See the difference? self lets you use stored data without re-passing it!


print("\n" + "="*50)


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================
# 1. Class = blueprint/template (the cookie cutter)
# 2. Object = actual instance you create (the cookie)
# 3. __init__ = runs when object is created, stores initial data
# 4. self = "this specific object" (changes depending on which object calls the method)
# 5. Methods = functions that belong to a class and can use self
# 6. Attributes = variables stored in an object (self.name, self.age, etc.)