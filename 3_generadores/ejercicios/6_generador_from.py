#Generador con yield from
'''
Crea un generador letras_palabras(frase) que devuelva cada letra de cada palabra usando yield from
'''
def letras_palabras(frase):
    for palabra in frase.split():
        yield from palabra
        
for i in letras_palabras("Hola mundo"):
    print(i)