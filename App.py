# ---------------------------- Variables in Python ----------------------------

# # integer value
# student_count = 1000
# # floating numbers
# rating = 4.8
# # Boolean value
# is_published = True
# # String value
# print("total students are :", student_count)

# # ---------------------------- String in Python --------------------------------
# course_name = "Python Programming"

# # to get the first character
# print(course_name[0])
# # to get the first three character
# print(course_name[0:3])
# # to get the last character
# print(course_name[-1])
# # to get the last three character
# print(course_name[-3:])
# # to get the length of string
# print(len(course_name))

# # ---------------------------- String problems in Python --------------------------------
# # you have to use Python Escape Sequence Character (\) to include special characters in a string.

# devComputer = "Kooshin\"s computer"
# print(devComputer)
# # ----------------------------  formatted Strings  in Python --------------------------------

# firstName = "Abdirahman"
# lastName = "Kooshin"

# fullname = f"{firstName} {lastName} is a developer at Google."

# print(fullname)

# # ----------------------------   String Methods  in Python --------------------------------
# course = "python Programming"
# print(course.upper())
# print(course.lower())
# print(course.title())
# print(course.find("o"))
# print(course.replace("p", "t"))
# # Case sensative
# print("programming" in course)
# print("Programming" in course)

# # ----------------------------  Numbers Operators  in Python --------------------------------

# print(10 + 3)
# print(10 - 3)
# print(10 * 3)
# print(10 / 3)   # float division
# print(10 // 3)  # integer division
# print(10 % 3)   # modulus
# print(10 ** 3)  # exponentiation


# x = 10
# x = x + 3
# print(x)
# # augmented assignment operator
# x += 3
# print(x)

# ---------------------------- Inputs  in Python --------------------------------

# name = input("what is your name ? ")
# print("Hello " + name)
# Controll Flow

# age = 44

# if age <= 18:
#     print("Teenager")
# elif age == 22:
#     print("Normal age")

# else:
#     print("Over age ")


# LOOOOPS

# for LOOOP

# for i in range(10):
#     print(f"this is {i}")


# # While LOOOOP
# i = 0
# while i < 10:
#     print(i)
#     i += 1


# me = 10000


# # this is infinte loop
# while me > 5:
#     print(f"Intaa shaqeynayso mushaar waad leedahay {me}")
#     me += 1


#  List


# old
# square = []

# for i in range(10):
#     square.append(i*i)
# print(f"The square of this {i} is {square}")


# new

# square = [i*i for i in range(5)]
# print(square)


#  Data Structure

# Array

fruits = ["Apple ", "mongo", "banaana"]

# List

# fruit = (1, 2, 3, 3)
# print(fruit)

# set number

# fruit = {1, 2, 3, 3}
# print(fruit)


#  Dictionary


person = {
    "name": "Abdirahman kooshin",
    "age": 22
}


person["city "] = "Mogadishu"
person["DOB"] = 2003

# print(person)



# String manipulation

greet = "Hello"
name =  "Kooshin"

# print(greet + name)

# by using f string 

message = f"{greet} {name}"

# print(message)

# print(message.lower())
# print(message.upper())
# print(message.title())



# functions in python


def greet():
    return("hello ")

print(greet())

def user(name):
    return f"hello {name}"

print(user("idiris"))


def fam(firstName="Abdirahman", lastName="Kooshin"):

    return f"hello {firstName} {lastName}"
# print(fam(firstName="mohamed"))


# def add(num1,num2):
#     return num1 + num2


# print(add(5,10))


# Lambda function or expression

add = lambda a,b : a+b

print(add(10,210))


import math 

print(math.sqrt(25))


from datetime import date 

print(date.today())




