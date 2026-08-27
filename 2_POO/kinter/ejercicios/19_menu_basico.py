from tkinter import *

ventana = Tk()
ventana.geometry("300x200")

barra = Menu(ventana)

archivo  = Menu(barra, tearoff=0)
archivo.add_command(label="Nuevo")
archivo.add_command(label="Salir")

barra.add_cascade(label="Archivo", menu=archivo)

ventana.config(menu=barra)

ventana.mainloop()