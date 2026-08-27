#Conversacion de tipo con valueError
'''
Crea una funcion convertir_a_entero(cadena) que convierte una cadena a entero y maneje errores
'''
def convertir_a_entero(cadena):
    try:
        return int(cadena)
    except ValueError:
        return "Error: NO es un numero valido"

print(convertir_a_entero("123"))
print(convertir_a_entero("abc"))