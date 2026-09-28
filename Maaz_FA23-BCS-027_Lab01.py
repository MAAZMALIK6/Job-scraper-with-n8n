# Name: Maaz
# Registration No: FA23-BCS-027
# Lab 01: Python Basics

# Lab Task 1
marks = int(input("Enter marks (1-100): "))
if marks < 50:
    print("Grade F")
elif marks <= 60:
    print("Grade E")
elif marks <= 70:
    print("Grade D")
elif marks <= 80:
    print("Grade C")
elif marks <= 90:
    print("Grade B")
else:
    print("Grade A")

# Lab Task 2
n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact = fact * i
print("Factorial is", fact)

# Lab Task 3
terms = int(input("Enter number of terms: "))
a, b = 0, 1
for i in range(terms):
    print(a, end=" ")
    a, b = b, a + b
print()
