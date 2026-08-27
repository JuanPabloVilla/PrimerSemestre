from tkinter import *

def verificar():
    numero = int(caja.get())
    if numero % 2 == 0:
        resultado.config(text="Es par")
    else:
        resultado.config(text="Es impar")

ventana = Tk()
ventana.geometry("300x200")

caja = Entry(ventana)
caja.pack()

Button(ventana, text="Verificar", command=verificar).pack()

resultado = Label(ventana)
resultado.pack()

ventana.mainloop()