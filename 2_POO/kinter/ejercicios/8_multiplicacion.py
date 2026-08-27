from tkinter import *

def multiplicacion():
    r = int(c1.get()) * int(c2.get())
    resultado.config(text=r)

ventana = Tk()
ventana.geometry("300x200")

c1 = Entry(ventana)
c1.pack()

c2 = Entry(ventana)
c2.pack()

Button(ventana, text="Resultado", command=multiplicacion).pack()

resultado = Label(ventana)
resultado.pack()

ventana.mainloop()