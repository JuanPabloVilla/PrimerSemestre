from tkinter import *

def pares():
    texto.delete("1.0", END)
    for i in range(2,21,2):
        texto.insert(END, str(i) +"\n")
        

ventana = Tk()
ventana.geometry("300x200")
ventana.title("Pares")

Button(ventana, text="Mostrar", command=pares).pack()

texto = Text(ventana)
texto.pack()

ventana.mainloop()