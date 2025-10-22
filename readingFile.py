# File I/O operations


# to write something in our file we have to use. ===> with keyword


with open("data.py", "w") as file:
    file.write("name='koshin'\n")



with open("data.txt", "r") as file:
    content = file.read()
    print(content)



