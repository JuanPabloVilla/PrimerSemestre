#Generador de palabras de una frase
'''
Crea un generador palabras(frase) que devuelva una palabra por vez
'''

def palabras(frase):
    for palabra in frase.split():
        yield palabra
for i in palabras("hola mundo desde python"):
    print(i)