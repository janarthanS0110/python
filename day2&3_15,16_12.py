
# 1. Extract Even and Odd Numbers

a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even = [i for i in a if i % 2 == 0]
odd = [i for i in a if i % 2 != 0]

print("Even:", even)
print("Odd:", odd)

#-----------------------------------------------------------


#2. Character Frequency Using Dictionary Comprehension

a = "aabbbccccdd"

b = {i: a.count(i) for i in set(a)}

print(b)


#-----------------------------------------------------------

# 3. Remove Duplicates and Find Second Largest

a = [10, 20, 30, 40, 50, 50, 30, 20]

b = sorted({i for i in a})

if len(b) >= 2:
    print("Second Largest:", b[-2])
else:
    print("Second Largest Does Not Exist")

#-----------------------------------------------------------


 #4. Flatten a Nested List

a = [[1, 2], [3, 4], [5, 6], [7, 8]]

b = [j for i in a for j in i]

print("Flattened List:", b)


#------------------------------------------------------------

# 5. Group Words Based on Their Length

a = ["apple", "bat", "cat", "banana", "dog", "mango"]

b = {
    i: [j for j in a if len(j) == i]
    for i in {len(j) for j in a}
}

print(b)

# 6. Calculator With Multiple Exception Handling

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)

except ValueError:
    print("Enter valid numbers")

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Calculator Completed")


#------------------------------------------------------------

 #7. List Index Validation

a = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter index: "))
    print("Element:", a[index])

except ValueError:
    print("Enter an integer")

except IndexError:
    print("Index does not exist")

#-----------------------------------------------------------

#8. Positive Number Validation Using Raise

try:
    num = int(input("Enter a number: "))

    if num <= 0:
        raise ValueError("Number must be positive")

    print("Valid Number:", num)

except ValueError as e:
    print("Error:", e)

#------------------------------------------------------------

#9. File Handling With Exception Handling

try:
    with open("data.txt", "r") as file:
        data = file.read()
        print(data)

except FileNotFoundError:
    print("File does not exist")

except PermissionError:
    print("Permission denied")

#-----------------------------------------------------------

# 10. Bank Withdrawal Using Custom Exception

class InsufficientBalance(Exception):
    pass


balance = 5000

try:
    withdraw = int(input("Enter withdrawal amount: "))

    if withdraw <= 0:
        raise ValueError("Enter a positive amount")

    if withdraw > balance:
        raise InsufficientBalance("Insufficient Balance")

    balance -= withdraw

    print("Withdrawal Successful")
    print("Remaining Balance:", balance)

except ValueError as e:
    print("Error:", e)

except InsufficientBalance as e:
    print("Error:", e)


# 11. Execute Function Before and After

def decorator(func):

    def wrapper():
        print("Before Function")

        func()

        print("After Function")

    return wrapper


@decorator
def display():
    print("Python Programming")


display()


# ------------------------------------------------------------

# 12. Decorator With Arguments and Return Value

def decorator(func):

    def wrapper(*args, **kwargs):
        print("Calculation Started")

        result = func(*args, **kwargs)

        print("Result:", result)

        return result

    return wrapper


@decorator
def add(a, b):
    return a + b


x = add(10, 20)
print("Returned Value:", x)


