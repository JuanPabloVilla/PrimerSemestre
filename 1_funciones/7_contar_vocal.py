def contar_vocales(texto):
    texto = texto.lower()
    vocales = "aeiou"
    espacio = " "
    contadorespacio=0
    contador=0
    for i in texto:
        if i in vocales:
            contador+= 1
        if i in espacio:
            contadorespacio+=1
    return contador, contadorespacio

palabra = input("Ingresa la palabra: \n")
print(contar_vocales(palabra))