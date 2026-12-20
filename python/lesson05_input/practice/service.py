# Gyan Builds AI · Lesson 05 · Practice
# service.py: years of service (input + casting + join)

start = input("How old were you on your start date? ")
end = input("How old are you today? ")

years = int(end) - int(start)      # cast before subtracting
print("Congratulations on " + str(years) + " years of service!")
