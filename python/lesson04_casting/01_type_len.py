# Gyan Builds AI · Lesson 04 · Data types, type casting
# 01_type_len.py: type() and len()

big = 2 ** 100              # 2 to the power 100
print(big, type(big))       # a huge int: no size limit
print(type(23.5), type(False), type("AI"))

name = "Gyan AI"            # 7 characters
print(len(name))            # len: spaces count too
print(len("20"))            # text has a length: 2
