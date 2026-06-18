# try:
#     number = int(input("Enter a number:"))
#     print("You entered:",number)
# except:
#     print("Oops! That was not a valid number.")


# try:
#     a = int(input("Enter numerator:"))
#     b = int(input("Enter denonimator:"))
#     result = a/b
#     print("Result:",result)
# except ZeroDivisionError:
#     print("Error:You cannot divide by zero")

# try:
#     num = int(input("Enter a number:"))
#     print(10/num)
# except ValueError:
#     print("You must enter a valid number.")
# except ZeroDivisionError:
#     print("Cannot divide by zero")

# try:
#     num = int(input("Enter a number:"))
# except:
#     print("Invalid input:")
# else:
#     print("You entered:",num)
# finally:
#     print("Program finished.")

# age = int(input("Enter your age:"))
# if age < 0:
#     raise ValueError("Age cannot be negative")
# else:
#     print("Age recorded:",age)

# while True:
#     try:
#         num = int(input("Enter a number:"))
#         print("You have entered:",num)
#         break
#     except ValueError:
#         print("Invalid number! Please try again")

# try:
#     a = float(input("Enter first number: "))
#     b = float(input("Enter second number: "))
#     print("Sum:", a + b)
#     print("Division:", a / b)
# except ValueError:
#     print("Please enter valid numbers!")
# except ZeroDivisionError:
#     print("Cannot divide by zero!")

# try:
#     username = input("Enter username:")
#     password = input("Enter password:")

#     if username == "" or password == "":
#         raise ValueError("username or password canot be empty.")
    
#     print(f"Welcome.{username}!")
# except ValueError as e:
#     print(e)



# OOP
# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         print(f"Hello , my name is {self.name} and I am {self.age} years old.")

# p1 = Person("Adewale",25)
# p1.greet()

# class Vechiles:
#     wheels = 4
#     def __init__(self,brand,model,color):
#         self.brand = brand
#         self.model = model
#         self.color = color



#     def greet(self):
#         print(f"I use a {self.brand} ,model {self.model} ,color {self.color},it has {self.wheels} wheels")

# g1 = Vechiles("Mercedes Benz G 580","G 580","Pink")
# g1.greet()

# class Animal:
#     def sound(self):
#         print("Animal sounds")

# class Dog(Animal):
#     def bark(self):
#         print("Dog barks")

# dog = Dog()
# dog.sound()
# dog.

