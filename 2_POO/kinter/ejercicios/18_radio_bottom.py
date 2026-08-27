from tkinter import *

ventana = Tk()
ventana.geometry("300x200")

seleccion = StringVar()

Radiobutton(ventana, text="Masculino", variable=seleccion, value="M").pack()
Radiobutton(ventana, text="Femenino", variable=seleccion, value="F").pack()

ventana.mainloop()