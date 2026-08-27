from tkinter import *
from tkinter import messagebox

def saludar():
    messagebox.showinfo("Mensaje","Bienvenido")

ventana = Tk()
ventana.geometry("300x200")
Button(ventana, text="Saludar", command=saludar).pack()

ventana.mainloop()

