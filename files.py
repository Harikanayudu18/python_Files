# newfile
# file = open("demo.txt", "x")
# file.close()

# file=open("demo.txt","r")
# data=file.read()
# print(data)
# file.close()
# file=open("demo.txt","r")
# data=file.read(5)
# print(data)
# file.close()

#read one line
# file=open("demo.txt","r")
# data=file.readline()
# print(data)
# file.close()

# read all lines
# file=open("demo.txt","r")
# data=file.readlines()
# print(data)
# file.close()

#old data gets deleted
# file=open("demo.txt","w")
# file.write("python files")
# file.close()

# file = open("newfile.txt", "x")
# file.close()

# Cursor Position Using tell()
# file = open("demo.txt", "r")
# print(file.tell())
# file.read(5)
# print(file.tell())
# file.close()

# Move Cursor Using seek()
# file = open("demo.txt", "r")
# print(file.read(5))
# file.seek(0)
# print(file.read())
# file.close()

# Using with
# with open("demo.txt", "r") as file:
#     data = file.read()
#     print(data)

# Check File Exists
# import os
# if os.path.exists("demo.txt"):
#     print("File exists")
# else:
#     print("File not found")

# Delete File
# import os
# os.remove("demo.txt")

# Rename File
# import os
# os.rename("demo.txt", "python.txt")

# Exception Handling
# try:
#     file = open("demo.txt", "r")
#     print(file.read())
# except FileNotFoundError:
#     print("File not found")

# Count Characters
# with open("python.txt", "r") as file:
#     data = file.read()
# print(len(data))

# Count Words
# with open("python.txt", "r") as file:
#     data = file.read()
# words = data.split()
# print(len(words))

# Count Lines
# with open("python.txt", "r") as file:
#     lines = file.readlines()
# print(len(lines))

# Loop Through File
# with open("python.txt", "r") as file:
#     for line in file:
#         print(line)

# Store User Input in File
# name = input("Enter your name: ")
# with open("python.txt", "w") as file:
#     file.write(name)

# Read User Saved Data
# with open("python.txt", "r") as file:
#     print(file.read())

# Mini Notes App
# note = input("Write note: ")
# with open("notes.txt", "a") as file:
#     file.write(note + "\n")

# Student Record System
# name = input("Enter student name: ")
# marks = input("Enter marks: ")
# with open("students.txt", "a") as file:
#     file.write(name+"-"+marks+"\n")

with open("students.txt","r") as file:
    print(file.read())