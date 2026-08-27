
#Sistema de Registro de Vehículos

'''
PLANTEAMIENTO DE LA ACTIVIDAD
Un concesionario de vehículos desea un pequeño sistema para registrar los datos
básicos de los automóviles que llegan a exhibición.
El programa debe permitir ingresar:
• Marca del vehículo.
• Modelo del vehículo.
• Año del vehículo.
Al presionar el botón "Registrar Vehículo", el sistema debe mostrar la información
registrada en pantalla.
El desarrollo debe realizarse utilizando Programación Orientada a Objetos y la
biblioteca Tkinter.

REQUISITOS
1. Crear una clase llamada Vehiculo.
2. Crear una clase llamada Aplicacion.
3. Utilizar tres etiquetas (Label).
4. Utilizar tres cajas de texto (Entry).
5. Utilizar un botón (Button).
6. Mostrar la información registrada en un Label.
7. Utilizar métodos dentro de las clases.
'''

import tkinter as tk

#Ventana
ventana = tk.Tk()

ventana.geometry("400x360")

ventana.title("Registro")

class vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
    
          
class aplicacion(vehiculo):
    def __init__(self, marca, modelo, año):
        super().__init__(marca, modelo)
        self.año = año

         
    def ingreso_datos(self):
        self.texto_marca = tk.Label(ventana, text="Ingrese la marca del vehiculo",font=("comfortaa", 10, "bold"))
        self.texto_marca.pack(pady=8)
        self.entrada_marca = tk.Entry(ventana)
        self.entrada_marca.pack(pady=8)
        
        self.texto_modelo = tk.Label(ventana, text="Ingrese el modelo del vehiculo",font=("comfortaa", 10, "bold"))
        self.texto_modelo.pack(pady=8)
        self.entrada_modelo = tk.Entry(ventana)
        self.entrada_modelo.pack(pady=8)
        
        self.texto_modelo = tk.Label(ventana, text="Ingrese el año del vehiculo", font=("comfortaa", 10, "bold"))
        self.texto_modelo.pack(pady=8)
        self.entrada_anio = tk.Entry(ventana)
        self.entrada_anio.pack(pady=8)
        
    def mostrar_info(self):     
        marca = self.entrada_marca.get()
        modelo = self.entrada_modelo.get()
        anio = self.entrada_anio.get()
        
        data = aplicacion(marca, modelo, anio)
        
        tk.Label(ventana, text="Datos ingresados:").pack()
        tk.Label(ventana, text=f"Marca: {data.marca}\nModelo: {data.modelo}\nAño: {data.año}").pack()
    
    def boton(self):
        tk.Button(ventana, text="Aceptar", font=("comfortaa", 10, "bold")   ,command=self.mostrar_info).pack(pady=8)
        
registro = aplicacion("", "","")
registro.ingreso_datos()
registro.boton()


ventana.mainloop()
