'''
PLANTEAMIENTO DE LA ACTIVIDAD  

Una institución educativa desea un pequeño programa de escritorio para registrar las notas de un estudiante. Para facilitar el mantenimiento del programa, se debe usar una función que reciba las notas y retorne el promedio.  

OBJETIVO DE APRENDIZAJE  

Comprender cómo definir una función, usar parámetros y retornar valores en Python. El mismo debe estar desarrollado en un entorno de ventanas con la biblioteca Tkinter. El sistema debe permitir: 
    
• Ingresar el nombre del estudiante.  

• Ingresar tres notas.  

• Calcular el promedio.  

• Mostrar si el estudiante:  
    o Aprueba (promedio mayor o igual a 3.0).  
    o Reprueba (promedio menor a 3.0).  

• Mostrar los resultados en pantalla utilizando Tkinter. 
'''

from tkinter import *

ventana = Tk()

ventana.title("Calculadora de notas")

ventana.geometry("300x400")

ventana.config(bg="#000080")

def espacio():
    espacio = Label(ventana)
    espacio.pack()
    espacio.config(bg="#000080")

def promedio():
    nombre = nm.get()
    a = float(n1.get())
    b = float(n2.get())
    c = float(n3.get())
    suma = a+b+c
    prom = suma/3
    if prom >= 3.0:
        calculo.config(text=f"\nEl promedio de {nombre} es: {prom}\n \nAprueba")
    else:
        calculo.config(text=f"\nEl promedio de {nombre} es: {prom}\n \nReprueba")

espacio()

name = Label(ventana,fg="#ffffff",font=("Arial",12) ,text="Nombre Estudiante")
name.config(bg="#000080")
name.pack()

nm = Entry(ventana)
nm.pack()

espacio()

num1 = Label(ventana,fg="#ffffff",font=("Arial",12) , text="Primera Clasificacion")
num1.config(bg="#000080")
num1.pack()

n1 = Entry(ventana)
n1.pack()

espacio()

num2 = Label(ventana,fg="#ffffff" ,font=("Arial",12), text="Segundo Clasificacion")
num2.config(bg="#000080")
num2.pack()

n2 = Entry(ventana)
n2.pack()

espacio()

num3 = Label(ventana, fg="#ffffff",font=("Arial",12) ,text="Tercera Clasificacion")
num3.config(bg="#000080")
num3.pack()

n3 = Entry(ventana)
n3.pack()

espacio()

Button(ventana, text="Calcular", command=promedio).pack()

calculo = Label(ventana, fg="#ffffff")
calculo.config(bg="#000080")
calculo.pack()

ventana.mainloop()