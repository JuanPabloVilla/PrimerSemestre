from tkinter import *
from tkinter import messagebox

def salir():
    respuesta = messagebox.askyesno("Salir","¿Desea salir?")
    
    if respuesta:
        ventana.destroy()
        
ventana = Tk()
ventana.geometry("300x200")

Button(ventana, text="Salir", command=salir).pack()

ventana.mainloop()