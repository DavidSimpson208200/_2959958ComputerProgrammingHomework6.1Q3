def factorial(x):
    if x <= -1:
        return "Not defined"
    elif x == 0 or x == 1:
        return 1
    else:
        return x * factorial(x-1)
x = int(input("Enter a number for factorial calculation: "))
print("The result is: ",factorial(x))