import tkinter as tk
from tkinter import ttk, messagebox
from crud import crear_estudiantes, listar_estudiantes, actualizar_estudiante, eliminar_estudiante
from conexion import conectar

def cargar_datos():
    for i in tabla.get_children():
        tabla.delete(i)
    con = conectar()
    cursor = con.cursor()
    cursor.execute("SELECT * FROM estudiantes")
    for i in cursor.fetchall():
        tabla.insert("","end",value=i)
    con.close()

def agregar():
    if not entrada_nombre.get() or not entrada_edad.get() or not entrada_carrera.get():
        messagebox.showwarning ("Campos vacios","Completa todos los campos.")
        return
    try:
        crear_estudiantes(entrada_nombre.get(), int(entrada_edad.get()),  entrada_carrera.get())
        cargar_datos()
        limpiar()
    except Exception as e:
        messagebox.showerror("Error",str(e))

def actualizar():
    seleccion = tabla.selection()
    if not seleccion:
        messagebox.showwarning("Selecciona","Selecciona un estudiante.")
        return
    id_estudiante=tabla.item(seleccion[0])['values'][0]
    try:
        actualizar_estudiante(id_estudiante, entrada_nombre.get(), int(entrada_edad.get()), entrada_carrera.get())
        cargar_datos()
        limpiar()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def eliminar():
    seleccion = tabla.selection()
    if not seleccion:
        messagebox.showwarning("Selecciona", "Selecciona un estudiante.")
        return
    id_estudiante = tabla.item(seleccion[0])['values'][0]
    if messagebox.askyesno("Eliminar", "¿Desea eliminar este estudiante?"):
        try:
            eliminar_estudiante(id_estudiante)
            cargar_datos()
            limpiar()
        except Exception as e:
            messagebox.showerror("Error", str(e))

def seleccionar_fila(event):
    seleccion = tabla.selection()
    if seleccion:
        valores=tabla.item(seleccion[0])['values']
        entrada_nombre.delete(0, tk.END)  
        entrada_edad.delete(0,tk.END)
        entrada_carrera.delete(0, tk.END)
        entrada_nombre.insert(0, valores[1])
        entrada_edad.insert(0,valores[2])
        entrada_carrera.insert(0,valores[3])

def limpiar():
    entrada_nombre.delete(0,tk.END)
    entrada_edad.delete(0,tk.END)
    entrada_carrera.delete(0,tk.END)
    tabla.selection_remove(tabla.selection())

# --- INTERFAZ ---
ventana = tk.Tk()
ventana.title("CRUD Estudiantes")
ventana.geometry("800x500")

# Formulario
frame_form = tk.Frame(ventana)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Nombre:").grid(row=0,column=0)
entrada_nombre=tk.Entry(frame_form)
entrada_nombre.grid(row=0,column=1)

tk.Label(frame_form, text="Edad:").grid(row=1,column=0)
entrada_edad=tk.Entry(frame_form)
entrada_edad.grid(row=1,column=1)

tk.Label(frame_form, text="Carrera:").grid(row=2,column=0)
entrada_carrera=tk.Entry(frame_form)
entrada_carrera.grid(row=2,column=1)

# Botones
frame_botones=tk.Frame(ventana)
frame_botones.pack()

tk.Button(frame_botones, text="Crear", command=agregar).grid(row=0, column=0,padx=5)
tk.Button(frame_botones, text="Actualizar", command=actualizar).grid(row=0, column=1,padx=5)
tk.Button(frame_botones, text="Eliminar", command=eliminar).grid(row=0, column=2,padx=5)
tk.Button(frame_botones, text="Limpiar", command=limpiar).grid(row=0, column=3,padx=5)

# Tabla
tabla = ttk.Treeview(ventana,columns=("ID", "Nombre", "Edad", "Carrera"), show="headings")
tabla.heading("ID", text="ID")

#...
tabla.bind("<<TreeviewSelect>>", seleccionar_fila)

tabla.pack(fill=tk.BOTH, expand=True, pady=10)

cargar_datos()
ventana.mainloop()