from crud import *

def menu():
    while True:
        print("\n---Menu CRUD estudiantes ---")
        print("1. Crear Estudiante")
        print("2. Listar estudiantes")
        print("3.Actualizar estudiantes")
        print("4. Eliminar estudiante")
        print("5. Salir")

        opcion = input("Selecciona una opcion")

        if opcion == "1":
            nombre=input("Nombre: ")
            edad= int(input("Edad: "))
            carrera = input("Carrera: ")
            crear_estudiantes(nombre, edad, carrera)
        elif opcion == "2":
            listar_estudiantes()
        elif opcion == "3":
            listar_estudiantes()
            id = int(input("ID del estudiante a actualizar"))

            nombre=input("Nuevo nombre: ")
            edad=int(input("Nueva edad: "))
            carrera=input("Nueva carrera: ")
            actualizar_estudiante(id,nombre,edad,carrera)
        elif opcion == "4":
            listar_estudiantes()
            id = int(input("ID del estudiante a eliminar: "))
            eliminar_estudiante(id)
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion no valida.")

menu()