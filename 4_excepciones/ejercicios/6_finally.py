#Finally para limpiar recursos
'''
Crea una funcion leer_archivo(nombre) que abra un
archivo yu lo cierre correctamente usando finally
'''
def leer_archvio(nombre):
    try:
        archivo = open(nombre, "r")
        contenido = archivo.read()
        return contenido
    except FileNotFoundError:
        return "Error: Archivo no encontrado"
    finally:
        try:
            archivo.close()
        except:
            pass

print(leer_archvio("ejemplo.txt"))