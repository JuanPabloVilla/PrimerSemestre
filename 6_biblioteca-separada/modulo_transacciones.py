import tkinter as tk
from tkinter import ttk, messagebox

class VistaTransacciones(tk.Frame):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db
        self.libro_consultado = None
        self.construir_ui()

    def construir_ui(self):
        frame_accion = ttk.LabelFrame(self, text="Registrar Movimiento", padding=15)
        frame_accion.pack(fill=tk.X, padx=10, pady=10)

        ttk.Label(frame_accion, text="ID del Libro:", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5, pady=5)
        self.entry_id = ttk.Entry(frame_accion, width=15, font=("Arial", 10))
        self.entry_id.grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(frame_accion, text="Consultar", command=self.consultar).grid(row=0, column=2, padx=5, pady=5)

        self.label_info = ttk.Label(frame_accion, text="Ingrese un ID y consulte", foreground="gray")
        self.label_info.grid(row=1, column=0, columnspan=3, pady=10)

        frame_botones = ttk.Frame(frame_accion)
        frame_botones.grid(row=2, column=0, columnspan=3, pady=5)
        self.btn_retirar = ttk.Button(frame_botones, text=" Registrar Retiro", command=lambda: self.procesar("Retiro"), state=tk.DISABLED)
        self.btn_retirar.pack(side=tk.LEFT, padx=10)
        self.btn_devolver = ttk.Button(frame_botones, text=" Registrar Devolución", command=lambda: self.procesar("Devolucion"), state=tk.DISABLED)
        self.btn_devolver.pack(side=tk.LEFT, padx=10)

        frame_hist = ttk.LabelFrame(self, text="Historial de Movimientos", padding=10)
        frame_hist.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.tree = self.crear_tabla(frame_hist, ("id", "titulo", "tipo", "fecha"), ("ID", "Título", "Tipo", "Fecha"), (80, 350, 120, 200))
        ttk.Button(frame_hist, text=" Actualizar Historial", command=self.cargar_historial).pack(pady=5)
        self.cargar_historial()

    def crear_tabla(self, parent, cols_id, cols_text, anchos):
        frame = ttk.Frame(parent)
        frame.pack(fill=tk.BOTH, expand=True)
        tree = ttk.Treeview(frame, columns=cols_id, show="headings")
        for col_id, col_text, ancho in zip(cols_id, cols_text, anchos):
            tree.heading(col_id, text=col_text)
            tree.column(col_id, width=ancho, anchor=tk.CENTER if col_id in ["id", "tipo"] else tk.W)
        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        tree.tag_configure('retiro', foreground='red')
        tree.tag_configure('devolucion', foreground='green')
        return tree

    def consultar(self):
        id_libro = self.entry_id.get().strip()
        if not id_libro.isdigit():
            return messagebox.showwarning("Advertencia", "Ingresa un ID numérico válido.")
        
        resultado = self.db.obtener_datos("SELECT titulo, estado FROM libro WHERE id_libro = %s", (id_libro,))
        if resultado:
            self.libro_consultado = {'id': id_libro, 'titulo': resultado[0]['titulo'], 'estado': resultado[0]['estado']}
            color = "green" if self.libro_consultado['estado'] == 'Disponible' else "red"
            self.label_info.config(text=f" '{self.libro_consultado['titulo']}' | Estado: {self.libro_consultado['estado']}", foreground=color)
            self.btn_retirar.config(state=tk.NORMAL if self.libro_consultado['estado'] == 'Disponible' else tk.DISABLED)
            self.btn_devolver.config(state=tk.NORMAL if self.libro_consultado['estado'] == 'Prestado' else tk.DISABLED)
        else:
            self.libro_consultado = None
            self.label_info.config(text=" Libro no encontrado.", foreground="red")
            self.btn_retirar.config(state=tk.DISABLED)
            self.btn_devolver.config(state=tk.DISABLED)

    def procesar(self, tipo):
        if not self.libro_consultado: return
        id_libro = self.libro_consultado['id']
        nuevo_estado = 'Prestado' if tipo == 'Retiro' else 'Disponible'
        
        self.db.ejecutar_consulta("UPDATE libro SET estado = %s WHERE id_libro = %s", (nuevo_estado, id_libro))
        self.db.ejecutar_consulta("INSERT INTO transaccion (id_libro, tipo) VALUES (%s, %s)", (id_libro, tipo))
        
        messagebox.showinfo("Éxito", f"Se registró el {tipo.lower()} del libro exitosamente.")
        self.entry_id.delete(0, tk.END)
        self.label_info.config(text="Ingrese un ID y consulte", foreground="gray")
        self.btn_retirar.config(state=tk.DISABLED)
        self.btn_devolver.config(state=tk.DISABLED)
        self.libro_consultado = None
        self.cargar_historial()

    def cargar_historial(self):
        for item in self.tree.get_children(): self.tree.delete(item)
        query = """SELECT t.id_transaccion, l.titulo, t.tipo, DATE_FORMAT(t.fecha, '%d/%m/%Y %H:%i') as fecha 
                   FROM transaccion t JOIN libro l ON t.id_libro = l.id_libro ORDER BY t.fecha DESC"""
        for row in self.db.obtener_datos(query):
            tag = 'retiro' if row['tipo'] == 'Retiro' else 'devolucion'
            self.tree.insert("", tk.END, values=(row['id_transaccion'], row['titulo'], row['tipo'], row['fecha']), tags=(tag,))