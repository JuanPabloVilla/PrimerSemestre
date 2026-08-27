from tkinter import *

def descenso():
    texto.delete("1.0", END)
    for i in range(10,0,-1):
        texto.insert(END, str(i)+"\n")
        
ventana = Tk()

Button(ventana, text="Iniciar",command=descenso).pack()

texto = Text(ventana)
texto.pack()

ventana.mainloop()