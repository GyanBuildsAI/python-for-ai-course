"""
Gyan Builds AI · Lesson 03 · Practice
my_card.py: print a small card three ways.
"""

name = "Gyan"                      # str
course = "Gen AI & Agentic AI"     # str
lesson = 3                         # int

print("Name:", name, "| Course:", course, "| Lesson:", lesson)
print("Name: {} | Course: {} | Lesson: {}".format(name, course, lesson))
print(f"Name: {name} | Course: {course} | Lesson: {lesson}")
print(name, course, lesson, sep=" | ")
