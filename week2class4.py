# import math
# print(math.sqrt(25))
# print(math.pow(2,5))
# print(math.pi)
# print(math.sin(math.pi))
# print(math.ceil(4.3))

import array
# numbers = array.array("d",[3.09,3.00,4.10])
# print(numbers)

# nums = array.array("i",[10,20,30,40])
# print(nums[0])
# nums[1] = 25
# print(nums)

# nums = array.array("i",[1,2,3])
# nums.append(4)
# print(nums)


# nums1 = array.array("i",[1,2,3])
# nums1.insert(1,5)
# print(nums1)

# nums2 = array.array("i",[1,2,3])
# nums2.remove(2)
# print(nums2)

# def greet():
#     print("Hello,World")
# greet()

# def greet_user(name):
#     print("Hello", name)
# greet_user("Adewale")

# def add(a,b):
#     return a + b
# result = add(5,3)
# print("Sum:",result)

# def add(a,b):
#     return a + b
# result = add(5,3)
# print("Sum:",result*2/4)

# def greet(name="Guest"):
#     print("Welcome,",name)
# greet()
# greet("Chelsea")

# def profile(name,age):
#     print(f"Name:{name},Age:{age}")

# profile(age=25,name="Chelsea")

# def sum_all(*numbers):
#     total = sum(numbers)
#     print("sum:",total)
# sum_all(1,2,3,4,5)

# def person_info(**info):
#     print(info)
# person_info(name="Adewale",age=23,city="Ibadan")

# def calculate (a,b):
#     sum_ = a+b
#     diff = a - b
#     return sum_,diff
# x,y =calculate(10,4)
# print("sum:",x,"Difference:",y)

# square = lambda x:x**2
# print(square(5))

# def outer():
#     def inner():
#         print("Inside inner functions")
#     inner()
# outer()

# for i in range (2,21,2):
#     print(i)

# for i in range(1,21):
#     if i % 2 == 0:
#         print(i)

# num = int(input("Enter a number:"))
# for i in range(1,13):
#         print(f"(num) x {i} = {num * i}")


# for i in range (10,0,-1):
#     print(i)

# num = int(input("Enter a number:"))
# count = 0
# while num > 0:
#     num//= 10
#     count += 1
# print("Number of digits:",count)

num = 1
total = 0 
while num <= 50:
    if num % 2 == 0:
        total += num
    num+= 1
print("Sum of even numbers:",total)