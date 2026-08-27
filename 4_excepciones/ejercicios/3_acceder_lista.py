#Indice fuera de rango
'''
Crea una funcion acceder_lista(lista, indice) que devuelva el
elemento del indice dado y maneje el error si esta fuera de rango
'''
def acceder_lista(lista, indice):
    try:
        return lista[indice]
    except IndexError:
        return "Error: indice fuera de rango"
    
print(acceder_lista([1,2,3],1))
print(acceder_lista([1,2,3],5))

