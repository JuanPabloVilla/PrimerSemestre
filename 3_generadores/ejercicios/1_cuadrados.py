def cuadrados():
    for i in range(1,6):
        yield i**2

for num in cuadrados():
    print(num)

    