from tkinter import *

def mayor_edad():
    edad = int(caja.get())
    if edad >= 18:
        verificar.config(text="Es mayor de edad")
    else:
        verificar.config(text="Es menor de edad")
    
ventana = Tk()
ventana.geometry("300x200")

caja = Entry(ventana)
caja.pack()

Button(ventana, text="Verificar", command=mayor_edad).pack()

verificar = Label(ventana)
verificar.pack()

ventana.mainloop()