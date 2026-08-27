
from tkinter import *

def abrir():
    nueva = Toplevel()
    nueva.title("Nueva ventana")
    nueva.geometry("500x400")

ventana = Tk()
ventana.geometry("300x200")

Button(ventana, text="Abrir",command=abrir).pack()

ventana.mainloop()
