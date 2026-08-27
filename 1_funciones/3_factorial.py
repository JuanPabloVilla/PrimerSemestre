def factorial(entero):
    tmp = 1
    for i in range(entero):
        tmp *= i+1
    return tmp

print(factorial(8))