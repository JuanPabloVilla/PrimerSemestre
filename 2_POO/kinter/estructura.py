#Importar tkinter
import tkinter as tk

#Crear ventana visual
ventana = tk.Tk()

#darle tamaño a la ventana
ventana.geometry("400x200")

#Titulo de la ventana
ventana.title("hola")

#Texto en la ventana
texto = Label(ventana, text="Primera ventana")
texto.pack()

#Mantener ventana abierta
ventana.mainloop()