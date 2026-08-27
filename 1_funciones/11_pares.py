def pares(n):
    lista =[]
    for i in range(0,n+1,2):
        lista.append(i)
    return lista
num=int(input("Ingrese el numero n: "))
print(pares(num))