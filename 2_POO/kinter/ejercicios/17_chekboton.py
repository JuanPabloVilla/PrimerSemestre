from tkinter import *

ventana = Tk()
ventana.geometry("300x200")
opcion = IntVar()

Checkbutton(ventana, text="Acepto", variable=opcion).pack()

ventana.mainloop()