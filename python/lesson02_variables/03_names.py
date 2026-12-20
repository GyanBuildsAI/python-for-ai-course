# Gyan Builds AI · Lesson 02 · Data and variables
# 03_names.py: naming rules for variables
# letters, digits, _ · no digit first · no keyword

user_name = "Gyan"       # OK: letters + underscore
_count = 5               # OK: can start with _
model2 = "gpt"           # OK: digit, but not first
age = 30                 # small a
Age = 31                 # capital A: DIFFERENT name
print(user_name, _count, model2, age, Age)

model_2 = "claude"       # fixed: letter first
class_name = "AI-101"    # fixed: not a keyword
print(model_2, class_name)
