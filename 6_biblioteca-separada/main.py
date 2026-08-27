import tkinter as tk
from tkinter import ttk
from conexion import Conexion
from modulo_autores import VistaAutores
from modulo_libros import VistaLibros
from modulo_transacciones import VistaTransacciones

def on_closing(root, db):
    """Cierra la conexión a la base de datos antes de salir"""
    db.cerrar()
    root.destroy()

def main():
    # 1. Inicializar ventana principal
    root = tk.Tk()
    root.title("Sistema de Biblioteca Modular")
    root.geometry("800x600")
    
    # 2. Crear una ÚNICA instancia de conexión para compartir entre módulos
    db = Conexion()
    
    # Verificar conexión al inicio
    if not db.conectar():
        tk.messagebox.showerror("Error Crítico", "No se pudo conectar a la base de datos. Revisa tus credenciales en conexion.py")
        return

    # 3. Crear el contenedor de pestañas (Notebook)
    notebook = ttk.Notebook(root)
    notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    # 4. Instanciar las vistas y pasarles la referencia de la base de datos (Inyección de Dependencias)
    tab_autores = VistaAutores(notebook, db)
    tab_libros = VistaLibros(notebook, db)
    tab_transacciones = VistaTransacciones(notebook, db)

    # 5. Agregar las vistas como pestañas
    notebook.add(tab_autores, text="Gestión de Autores")
    notebook.add(tab_libros, text="Gestión deLibros")
    notebook.add(tab_transacciones, text="Préstamos y Devoluciones")

    # 6. Configurar el cierre seguro de la aplicación
    root.protocol("WM_DELETE_WINDOW", lambda: on_closing(root, db))
    
    # 7. Iniciar el bucle principal
    root.mainloop()

if __name__ == "__main__":
    main()