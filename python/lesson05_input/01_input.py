# Gyan Builds AI · Lesson 05 · input()
# 01_input.py: input() always gives TEXT

name = input("Your name: ")     # waits for the user
print(name, type(name))         # a str
age = input("Your age: ")       # user types 30
print(age, type(age))           # still a str: "30"
print(int(age) + 1)             # cast first: 31
