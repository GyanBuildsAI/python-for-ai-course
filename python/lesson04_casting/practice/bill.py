# Gyan Builds AI · Lesson 04 · Practice
# bill.py: cast text to numbers before maths

qty = "42"                  # text, e.g. from a file
price = "199.50"            # text with a decimal

total = int(qty) * float(price)   # cast, then multiply
print(f"Total value: {total}")    # 8379.0

print(bool(""), bool("A"), bool(0), bool(3))  # False True False True
