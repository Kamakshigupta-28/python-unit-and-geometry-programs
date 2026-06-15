#Write a python program to print the swap of two variable without using third variable.
#where value of variable are taking from the user.
# Taking input from user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before swapping:")
print("a =", a)
print("b =", b)

# Swapping without third variable
a = a + b
b = a - b
a = a - b

print("After swapping:")
print("a =", a)
print("b =", b)