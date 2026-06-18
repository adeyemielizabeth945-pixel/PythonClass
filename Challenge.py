# print("Hello World")

# name = "Chelsea"
# age = 18
# country = "Nigeria"
# print(f"My name is {name}, i am {age}, i stay in {country}")

# a,b,c= 1 , 2 , 3
# print(a,b,c)

# text = "Chelsea"
# print(text.replace("Chelsea","Elizabeth"))

# name = input("Enter your name")
# greetings = ("Enter greeting message")

# d = 4
# print(type(d))
# e = 4.5
# print(type(e))
# f = "Mug"
# print(type(f))
# g = True
# print(type(g))

# """The first code will print an output hello world.
# The second code will print a sentence which includes \n
# my name , my country and my age
# .The third code prints the values of the variables.
# The 4th code swaps the values of the variables.
# The 5th code explains how we used input to enter the users name and \n
# also how to greet.
# The code shows how we can know each type of variables"""

# f,h = 9,4
# print(f + h)
# print(f - h)
# print(f * h)
# print(f / h)

# y = 6.9 
# print(int(y))

# lenght = 6
# width = 7
# area = (lenght * width)
# print(area)

# j = 10
# k = 4
# print(j//k)
# print(j%k)

# string = "Joy"
# integer = 7
# print(int(string))
# print(string(integer))

# word1 = "How"
# word2 = "are"
# # word3 = "you"
# print("{}" " {}" " {}.".format("How","are","you"))

# 

# num= input("Enter first number")
# print(["Even" , "Odd"] [num % 2])
# num1 = input("First number")
# num2 = input("second number")
# num3 = input("Third number")


# print("apple".count("p"))
# print("apple".lower())
# print("apple".upper())
# print("apple".title())

# word = "pears"
# print(word[::-1])


# text2 = "level"
# print(text2[::-1])

# vowels = "a,e,i,o,u"
# "bear".find(vowels)

# first = input("Enter first name: ")
# last = input("Enter last name: ")
# full_name = first.strip().title() + " " + last.strip().title()
# print(full_name)

# number = 7
# if number % 2 == 0:
#     print("Positive")
# elif number == 0 :
#     print("Zero")
# else:
#     print("Negative")

# s = int(input("Enter first number:"))
# t = int(input("Enter second number:"))
# u = int(input("Enter third number:"))
# if s >= t and s >= u:
#     print("The largest number is:",s)
# elif t >=s and t >= u:
#     print("The largest number is:",t)
# else:
#     print("The largest number is:",u)

# age2 = 23
# if age2>= 18:
#     print("You are eligible to vote.")
# else:
#     print("You are too young to vote")


# m = int(input("score:"))
# if m >= 50:
#     print("Pass")
# else:
#     print("Fail")

# year = int(input("Enter a year: "))

# if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
#     print(year, "is a leap year")
# else:
#     print(year, "is not a leap year")

# score = int(input("Enter your score: "))
# if score >= 80 and score <= 100:
#     print("Grade A")
# elif score >= 70:
#     print("Grade B")
# elif score >= 60:
#     print("Grade C")
# elif score >= 50:
#     print("Grade D")
# else:
#     print("Grade F")

# char = input("Enter a character: ").lower()
# if char in ['a', 'e', 'i', 'o', 'u']:
#     print("Vowel")
# else:
#     print("Consonant")


# num3 = float(input("Enter first number: "))
# num4 = float(input("Enter second number: "))
# choice = input("Enter operation (+, -, *, /): ")
# if choice == '+':
#     print("Result =", num3 + num4)
# elif choice == '-':
#     print("Result =", num3 - num4)
# elif choice == '*':
#     print("Result =", num3 * num4)
# elif choice == '/':
#     if num2 != 0:
#         print("Result =", num3 / num4)
#     else:
#         print("Cannot divide by zero")
# else:
#     print("Invalid operation")

# fruits = ["Avocado", "Pineapple","Grapes","Banana","Apple"]
# for fruits in fruits:
#     print(fruits)

# fruits = ["Avocado", "Pineapple","Grapes","Banana","Apple"]
# fruits.insert( 1,"Berries")
# fruits.remove("Apple")
# fruits.append("Mango")
# print(fruits)

# numbers = [12 ,46,78,35]
# ascend = sorted(numbers)
# descend = sorted(numbers, reverse=True)
# print("Ascending order:", ascend)
# print("Descending order:", descend)

# numbers =  [12 ,46,78,35]
# largest = max(numbers)
# smallest = min(numbers)
# print("Largest number:", largest)
# print("Smallest number:", smallest)

# list1 = ["apple", "banana"]
# list2 = ["Avocado", "Pineapple","Grapes"]
# combined_list = list1 + list2
# print("Combined list:", combined_list)


# fruits = ["Avocado", "Apple","Grapes","Banana","Apple"]
# count = fruits.count("Apple")
# print("Apple appears", count, "times")

# names = ("Chelsea","Joy","Elizabeth")
# for name in names:
#     print(name)

# primary_colors = {"Red","Blue","Yellow"}
# sec_colors = {"Green","Orange"}
# print(primary_colors | sec_colors)
# print(primary_colors & sec_colors)
# print(primary_colors - sec_colors)

# students = [
#     {"name": "Joy", "age": 20,"courses":["German","Biology"]},
#     {"name": "Pelumi", "age": 20 ,"courses":["Maths","Physics"]}
# ]
# for student in students:
#     print(f"{student['name']} studies {student['courses']} ") 

# students = {
#     "name": "Chelsea",
#     "age": 18,
#     "Country": "Nigerian"
# }
# students["School"] = "AU"
# del students["Country"]
# print(students.keys())
# print(students.values())

# for i in range (1,11,1):
#     print(i)

# num = int(input("Enter a number:"))
# for i in range(1,13):
#     print(num,"x","i","=",num*i)

# for i in range(2,50,2):
#     print(i)

# total = 0
# for i in range(1,101):
#     total += i
# print("Sum =", total)

# count = 10
# while count >= 1:
#     print("Count:",count)
#     count -=1 

# num = int(input("Enter a number:"))
# factorial = 1
# for i in range(1,num+1):
#     factorial *= i
# print("factorial =" ,factorial)

# for i in range(1,7):
#     print("*" * i)

# for i in range (1,11):
#     if i ==5:
#         continue
#     if i == 8:
#         break
# #     print(i)

# for x in range (1,4):
#     for y in range (1,4):
#         print(f"({x},{y})")

# numbers = [3,5,8,9]
# total = 0
# for number in numbers:
#     total += number
# print("sum =", total)

# fruits = ["apple","banana","cherry"]
# for fruit in fruits:
#     print(fruit)

