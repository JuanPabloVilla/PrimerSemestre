#Cpaturar division por cero
'''
Crea una funcion divir(a,b) que intente dividir a entre b y maneje el error de division por cero
'''

def dividir(a,b):
    try:
        resultado = a/b
        return resultado
    except ZeroDivisionError:
        return "Error: No se puede dividir entre cero"
    
print(dividir(10,2))
print(dividir(10,0))