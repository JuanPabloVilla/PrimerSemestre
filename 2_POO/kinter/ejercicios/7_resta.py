from tkinter import *

def resta():
    r = int(c1.get()) - int(c2.get())
    etiqueta.config(text=r)

ventana = Tk()
ventana.geometry("300x200")

c1 = Entry(ventana)
c1.pack()

c2 = Entry(ventana)
c2.pack()

Button(ventana, text="Resultado", command=resta).pack()

etiqueta = Label(ventana)
etiqueta.pack()

ventana.mainloop()