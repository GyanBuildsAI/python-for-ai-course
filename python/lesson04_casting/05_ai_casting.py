# Gyan Builds AI · Lesson 04 · Data types, type casting
# 05_ai_casting.py: LLM answers are always TEXT

tokens = "1200"             # tokens used (as text)
price = "0.5"               # price per 1000 tokens
rating = "4.5"              # an LLM's rating (text)
print(int(tokens) + 300)    # cast first: 1500

cost = int(tokens) / 1000 * float(price)
print(f"Cost: {cost}")      # 0.6
print(float(rating) >= 4)   # True: good answer
