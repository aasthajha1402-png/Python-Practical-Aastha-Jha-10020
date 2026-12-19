# Name: Aastha Jha
# Roll Number: 10020
# Unit: 2
# Question Number: 2.2

# Recursive Functions

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def sum_list(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + sum_list(numbers[1:])


# Default and Keyword Arguments

def student(name, course="Python"):
    print("Name:", name)
    print("Course:", course)


# Local and Global Variables

count = 0

def operations():
    global count
    count += 1
    local_variable = 100
    print("Local Variable:", local_variable)
    print("Global Count:", count)


# Lambda, Map and Filter

numbers = [1, 2, 3, 4, 5, 6, -2, -4]

positive = list(filter(lambda x: x > 0, numbers))
even = list(filter(lambda x: x % 2 == 0, positive))
squared = list(map(lambda x: x * x, even))

# Main Program

n = int(input("Enter a number: "))

print("Factorial:", factorial(n))
print("Fibonacci:", end=" ")

for i in range(n):
    print(fibonacci(i), end=" ")

print("\nSum of List:", sum_list([10, 20, 30]))

student(name="Aastha", course="CSE AI-ML")

operations()

print("Original List:", numbers)
print("Positive Numbers:", positive)
print("Even Numbers:", even)
print("Squared Numbers:", squared)