from tkinter import *

def contar():
    texto.delete("1.0",END)
    for i in range(1,10):
        texto.insert(END,str(i),+"\n")
        
ventana = Tk()
ventana.geometry("300x200")

Button(ventana, text="Contar", command=contar).pack()

texto = Text(ventana)
texto.pack()

ventana.mainloop()