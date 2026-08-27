import tkinter as tk
from tkinter import ttk, messagebox

class VistaAutores(tk.Frame):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db
        self.id_seleccionado = None
        self.construir_ui()
        self.cargar_datos()

    def construir_ui(self):
        frame_form = ttk.LabelFrame(self, text="Datos del Autor", padding=10)
        frame_form.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(frame_form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_nombre = ttk.Entry(frame_form, width=30)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Apellido:").grid(row=0, column=2, padx=5, pady=5)
        self.entry_apellido = ttk.Entry(frame_form, width=30)
        self.entry_apellido.grid(row=0, column=3, padx=5, pady=5)

        frame_btn = ttk.Frame(self)
        frame_btn.pack(fill=tk.X, padx=10, pady=5)
        ttk.Button(frame_btn, text="Guardar", command=self.guardar).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_btn, text="Actualizar", command=self.actualizar).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_btn, text="Eliminar", command=self.eliminar).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_btn, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)

        self.tree = self.crear_tabla(("id", "nombre", "apellido"), ("ID", "Nombre", "Apellido"), (50, 250, 250))
        self.tree.bind("<ButtonRelease-1>", self.seleccionar)

    def crear_tabla(self, cols_id, cols_text, anchos):
        frame = ttk.Frame(self)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        tree = ttk.Treeview(frame, columns=cols_id, show="headings")
        for col_id, col_text, ancho in zip(cols_id, cols_text, anchos):
            tree.heading(col_id, text=col_text)
            tree.column(col_id, width=ancho, anchor=tk.CENTER if col_id == "id" else tk.W)
        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        return tree

    def cargar_datos(self):
        for item in self.tree.get_children(): self.tree.delete(item)
        for row in self.db.obtener_datos("SELECT id_autor, nombre, apellido FROM autor ORDER BY id_autor DESC"):
            self.tree.insert("", tk.END, values=(row['id_autor'], row['nombre'], row['apellido']))

    def guardar(self):
        nombre, apellido = self.entry_nombre.get().strip(), self.entry_apellido.get().strip()
        if not nombre or not apellido:
            return messagebox.showwarning("Advertencia", "Nombre y Apellido son obligatorios.")
        if self.db.ejecutar_consulta("INSERT INTO autor (nombre, apellido) VALUES (%s, %s)", (nombre, apellido)):
            messagebox.showinfo("Éxito", "Autor guardado.")
            self.limpiar()
            self.cargar_datos()

    def actualizar(self):
        if not self.id_seleccionado: return messagebox.showwarning("Advertencia", "Selecciona un autor.")
        params = (self.entry_nombre.get().strip(), self.entry_apellido.get().strip(), self.id_seleccionado)
        if self.db.ejecutar_consulta("UPDATE autor SET nombre=%s, apellido=%s WHERE id_autor=%s", params):
            messagebox.showinfo("Éxito", "Autor actualizado.")
            self.limpiar()
            self.cargar_datos()

    def eliminar(self):
        if not self.id_seleccionado: return messagebox.showwarning("Advertencia", "Selecciona un autor.")
        if messagebox.askyesno("Confirmar", "¿Eliminar este autor?"):
            try:
                if self.db.ejecutar_consulta("DELETE FROM autor WHERE id_autor=%s", (self.id_seleccionado,)):
                    messagebox.showinfo("Éxito", "Autor eliminado.")
                    self.limpiar()
                    self.cargar_datos()
            except Exception:
                messagebox.showerror("Error", "No se puede eliminar: Tiene libros asociados.")

    def seleccionar(self, event):
        item = self.tree.selection()[0]
        valores = self.tree.item(item, "values")
        self.id_seleccionado = valores[0]
        self.entry_nombre.delete(0, tk.END); self.entry_nombre.insert(0, valores[1])
        self.entry_apellido.delete(0, tk.END); self.entry_apellido.insert(0, valores[2])

    def limpiar(self):
        self.id_seleccionado = None
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellido.delete(0, tk.END)