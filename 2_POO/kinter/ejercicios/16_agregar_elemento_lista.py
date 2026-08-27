
from tkinter import *

def agregar():
    lista.insert(END, caja.get())
    caja.delete(0, END)
    
ventana = Tk()
ventana.geometry("300x200")

caja = Entry(ventana)
caja.pack()

Button(ventana, text="Agregar", command=agregar).pack()

lista = Listbox(ventana)
lista.pack()

ventana.mainloop()
