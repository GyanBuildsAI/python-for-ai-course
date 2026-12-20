# Gyan Builds AI · Lesson 03 · Comments, keywords, print
# 05_fstrings.py: text + variables, 3 ways

name, lesson = "Gyan", 3        # unpacking (lesson 2)

print("Hi", name, "· lesson", lesson)               # 1
print("Hi {} · lesson {}".format(name, lesson))     # 2
print(f"Hi {name} · lesson {lesson}")              # 3

review = "Fast delivery, but the box was damaged."
prompt = f"Summarise this review: {review}"
print(prompt)                   # an AI prompt

note = """Line one
Line two"""                     # 3 quotes: many lines
print(note)
pin = "012"                     # keep it as text
print(pin)
