# Gyan Builds AI · Lesson 02 · Data and variables
# 05_assign.py: 4 ways to assign values

x = 12                   # 1. one value -> one name
print(x)

y = 12, 13.5, "AI"       # 2. many values -> one name
print(y, type(y))        #    a tuple (lesson 11)

a = b = c = 0            # 3. one value -> many names
print(a, b, c)

p, q, r = 10, 20, 30     # 4. many -> many, in order
print(p, q, r)           #    this is "unpacking"

m, n, o = 1, 2, 3        # fixed: counts match
print(m, n, o)
