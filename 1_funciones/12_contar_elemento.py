def contar(lista, elemento):
    contador = 0
    for i in lista:
        if i == elemento:
            contador += 1
    return contador

lista=[1,2,3,2,4,2,5,4]
print(contar(lista,2))
print(contar(lista,4))