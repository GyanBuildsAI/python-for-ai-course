# Gyan Builds AI · Lesson 04 · Data types, type casting
# 02_from_int.py: int -> float, bool, str

i = 25
print(float(i))             # 25.0
print(bool(i))              # True: not zero
print(bool(-25), bool(0))   # only 0 is False
print(str(i), type(str(i))) # "25" is now text

print(str(i) + " years")    # cast first: "25 years"
