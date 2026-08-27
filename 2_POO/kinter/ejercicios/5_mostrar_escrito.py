from tkinter import * 
from tkinter import messagebox

def mostrar():
    dato = entrada.get()
    messagebox.showinfo("Dato",dato)

ventana = Tk()

ventana.geometry("300x200")

entrada = Entry(ventana)
entrada.pack()

Button(ventana, text="Mostrar", command=mostrar).pack()

ventana.mainloop()