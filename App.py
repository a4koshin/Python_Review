# ---------------------------- Variables in Python ----------------------------

# integer value
student_count = 1000
# floating numbers
rating = 4.8
# Boolean value
is_published = True
# String value
print("total students are :", student_count)

# ---------------------------- String in Python --------------------------------
course_name = "Python Programming"

# to get the first character
print(course_name[0])
# to get the first three character
print(course_name[0:3])
# to get the last character
print(course_name[-1])
# to get the last three character
print(course_name[-3:])
# to get the length of string
print(len(course_name))

# ---------------------------- String problems in Python --------------------------------
# you have to use Python Escape Sequence Character (\) to include special characters in a string.

devComputer = "Kooshin\"s computer"
print(devComputer)
# ----------------------------  formatted Strings  in Python --------------------------------

firstName = "Abdirahman"
lastName = "Kooshin"

fullname = f"{firstName} {lastName} is a developer at Google."

print(fullname)

# ----------------------------   String Methods  in Python --------------------------------
course = "python Programming"
print(course.upper())
print(course.lower())
print(course.title())
print(course.find("o"))
print(course.replace("p", "t"))
# Case sensative
print("programming" in course)
print("Programming" in course)

# ----------------------------  Numbers Operators  in Python --------------------------------

print(10 + 3)
print(10 - 3)
print(10 * 3)
print(10 / 3)   # float division
print(10 // 3)  # integer division
print(10 % 3)   # modulus
print(10 ** 3)  # exponentiation


x = 10
x = x + 3
print(x)
# augmented assignment operator
x += 3
print(x)

# ---------------------------- Inputs  in Python --------------------------------

name = input("what is your name ? ")
print("Hello " + name)
