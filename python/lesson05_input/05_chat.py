# Gyan Builds AI · Lesson 05 · input()
# 05_chat.py: a mini AI app: question -> prompt

name = input("Your name: ")
question = input("Ask the AI: ")

prompt = f"User {name} asks: {question}"
print("=" * 30)
print(prompt)                   # later: send to an LLM
print("=" * 30)
