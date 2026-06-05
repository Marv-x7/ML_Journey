# Multiple errors handled
def divide(a, b):
    try:
        result = a / b
        print(f"{a} / {b} = {result}")
    except ZeroDivisionError:
        print("Error: can't divide by zero!")
    except TypeError:
        print("Error: use numbers only!")

divide(10, 2)      # works fine
divide(10, 0)      # zero division
divide(10, "five") # wrong type

# Error handling with files — very common in ML
def read_file(filename):
    try:
        with open(filename, "r") as f:
            print(f.read())
    except FileNotFoundError:
        print(f"Error: {filename} doesn't exist!")

read_file("students.txt")   # exists — works!
read_file("fake.txt")       # doesn't exist — handled!