# Gyan Builds AI · Lesson 04 · Data types, type casting
# 04_from_str.py: str -> int, float, bool

print(int("123"), float("123"))  # number text: OK
print(float("123.4"))       # decimal text: float OK
print(int(float("123.4")))  # 2 steps: float, int

print(bool(""), bool("AI"))  # empty -> False, else True
print(bool("False"))        # True! it's not empty
