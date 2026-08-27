import tkinter as tk
from tkinter import ttk, messagebox

class VistaLibros(tk.Frame):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db
        self.id_seleccionado = None
        self.lista_autores = {}
        self.construir_ui()
        self.cargar_combo_autores()
        self.cargar_datos()

    def construir_ui(self):
        frame_form = ttk.LabelFrame(self, text="Datos del Libro", padding=10)
        frame_form.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(frame_form, text="Título:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_titulo = ttk.Entry(frame_form, width=40)
        self.entry_titulo.grid(row=0, column=1, padx=5, pady=5, columnspan=2)

        ttk.Label(frame_form, text="Autor:").grid(row=1, column=0, padx=5, pady=5)
        self.combo_autor = ttk.Combobox(frame_form, width=38, state="readonly")
        self.combo_autor.grid(row=1, column=1, padx=5, pady=5, columnspan=2)

        ttk.Label(frame_form, text="Estado:").grid(row=2, column=0, padx=5, pady=5)
        self.combo_estado = ttk.Combobox(frame_form, values=["Disponible", "Prestado"], state="readonly", width=15)
        self.combo_estado.grid(row=2, column=1, padx=5, pady=5, sticky="w")
        self.combo_estado.set("Disponible")

        frame_btn = ttk.Frame(self)
        frame_btn.pack(fill=tk.X, padx=10, pady=5)
        ttk.Button(frame_btn, text="Guardar", command=self.guardar).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_btn, text="Actualizar", command=self.actualizar).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_btn, text="Eliminar", command=self.eliminar).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_btn, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)

        self.tree = self.crear_tabla(("id", "titulo", "autor", "estado"), ("ID", "Título", "Autor", "Estado"), (50, 300, 200, 100))
        self.tree.bind("<ButtonRelease-1>", self.seleccionar)

    def crear_tabla(self, cols_id, cols_text, anchos):
        frame = ttk.Frame(self)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        tree = ttk.Treeview(frame, columns=cols_id, show="headings")
        for col_id, col_text, ancho in zip(cols_id, cols_text, anchos):
            tree.heading(col_id, text=col_text)
            tree.column(col_id, width=ancho, anchor=tk.CENTER if col_id in ["id", "estado"] else tk.W)
        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        return tree

    def cargar_combo_autores(self):
        autores = self.db.obtener_datos("SELECT id_autor, CONCAT(nombre, ' ', apellido) as nombre_completo FROM autor")
        self.lista_autores = {a['nombre_completo']: a['id_autor'] for a in autores}
        self.combo_autor['values'] = list(self.lista_autores.keys())

    def cargar_datos(self):
        for item in self.tree.get_children(): self.tree.delete(item)
        query = """SELECT l.id_libro, l.titulo, CONCAT(a.nombre, ' ', a.apellido) as autor, l.estado 
                   FROM libro l JOIN autor a ON l.id_autor = a.id_autor ORDER BY l.id_libro DESC"""
        for row in self.db.obtener_datos(query):
            self.tree.insert("", tk.END, values=(row['id_libro'], row['titulo'], row['autor'], row['estado']))

    def guardar(self):
        titulo, nombre_autor, estado = self.entry_titulo.get().strip(), self.combo_autor.get(), self.combo_estado.get()
        if not titulo or not nombre_autor:
            return messagebox.showwarning("Advertencia", "Título y Autor son obligatorios.")
        id_autor = self.lista_autores[nombre_autor]
        # Se asigna editorial 1 por defecto para mantener la simplicidad de la interfaz
        if self.db.ejecutar_consulta("INSERT INTO libro (titulo, id_autor, id_editorial, estado) VALUES (%s, %s, 1, %s)", (titulo, id_autor, estado)):
            messagebox.showinfo("Éxito", "Libro guardado.")
            self.limpiar()
            self.cargar_datos()

    def actualizar(self):
        if not self.id_seleccionado: return messagebox.showwarning("Advertencia", "Selecciona un libro.")
        id_autor = self.lista_autores[self.combo_autor.get()]
        params = (self.entry_titulo.get().strip(), id_autor, self.combo_estado.get(), self.id_seleccionado)
        if self.db.ejecutar_consulta("UPDATE libro SET titulo=%s, id_autor=%s, estado=%s WHERE id_libro=%s", params):
            messagebox.showinfo("Éxito", "Libro actualizado.")
            self.limpiar()
            self.cargar_datos()

    def eliminar(self):
        if not self.id_seleccionado: return messagebox.showwarning("Advertencia", "Selecciona un libro.")
        if messagebox.askyesno("Confirmar", "¿Eliminar este libro?"):
            if self.db.ejecutar_consulta("DELETE FROM libro WHERE id_libro=%s", (self.id_seleccionado,)):
                messagebox.showinfo("Éxito", "Libro eliminado.")
                self.limpiar()
                self.cargar_datos()

    def seleccionar(self, event):
        item = self.tree.selection()[0]
        valores = self.tree.item(item, "values")
        self.id_seleccionado = valores[0]
        self.entry_titulo.delete(0, tk.END); self.entry_titulo.insert(0, valores[1])
        self.combo_autor.set(valores[2])
        self.combo_estado.set(valores[3])

    def limpiar(self):
        self.id_seleccionado = None
        self.entry_titulo.delete(0, tk.END)
        self.combo_autor.set("")
        self.combo_estado.set("Disponible")