def mayor_tres(a,b,c):
    mayor = a
    if b > mayor:
        mayor = b
    if c > mayor:
        mayor = c
    return mayor

num1 = int(input("Ingrese numero: \n"))
num2 = int(input("Ingrese numero: \n"))
num3 = int(input("Ingrese numero: \n"))
print(f"el numero mayor es: {mayor_tres(num1,num2,num3)}")