from tkinter import *

def suma():
    n1 = int(c1.get())
    n2 = int(c2.get())
    resultado.config(text=n1+n2)

ventana = Tk()
ventana.geometry("300x200")
c1 = Entry(ventana)
c1.pack()

c2 = Entry(ventana)
c2.pack()

Button(ventana, text="Resultado", command=suma).pack()

resultado = Label(ventana, text=" ")
resultado.pack()

ventana.mainloop()