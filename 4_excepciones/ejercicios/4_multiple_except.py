#Manejar multiples excepciones
'''
Crea una funcion operacion_compleja(a,b) que divida a entre b y 
convierta el resultado a entero, manejando division por cero y conversion invalida
'''
def operacion_compleja(a,b):
    try:
        resultado = a/b
        return int(resultado)
    except (ValueError, ZeroDivisionError) as error:
        return f"Error: {error}"
    
print(operacion_compleja(10,2))
print(operacion_compleja(10,0))