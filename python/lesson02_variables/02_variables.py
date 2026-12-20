# Gyan Builds AI · Lesson 02 · Data and variables
# 02_variables.py: a variable = a NAME for a value
# x = 10: the value 10 is stored, x points to it

x = 10                   # name x -> value 10
print(x)                 # the name gives the value
print(type(x))           # Python decided: int

x = "ten"                # same name, new value
print(x, type(x))        # now a str: dynamic

model = "llama-3.1-8b"   # str: an AI model's name
temperature = 0.7        # float: how creative
max_tokens = 500         # int: max answer length
stream = True            # bool: stream the answer?
print(model, temperature, max_tokens, stream)
