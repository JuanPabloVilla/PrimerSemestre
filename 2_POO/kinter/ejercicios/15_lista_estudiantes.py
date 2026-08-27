from tkinter import *

ventana = Tk()

lista = Listbox(ventana)

lista.insert(1,"Ana")
lista.insert(2,"Carlos")
lista.insert(3,"Pedro")

lista.pack()

ventana.mainloop()

