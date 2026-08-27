#Generador caracteres unicos de una cadena
'''
Crea un generador llamado caracteres_unicos(cadena) que devuelva,
uno por uno, los caracteres unicos de una cadena(es decir, que no se repitan)
'''

def caracteres_unico(cadena):
    for caracter in cadena:
        if cadena.count(caracter) ==1:
            yield caracter
    
for i in caracteres_unico("Programacion"):
    print(i)