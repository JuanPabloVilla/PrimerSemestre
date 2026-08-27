from conexion import conectar

def crear_estudiantes(nombre,edad,carrera):
    con=conectar()
    cursor=con.cursor()
    sql = "INSERT INTO estudiantes(nombre,edad,carrera) VALUES (%s,%s,%s)"
    valores = (nombre,edad,carrera)
    cursor.execute(sql, valores)

    con.commit()
    print("Estudiante registrado con exito")
    con.close()

def listar_estudiantes():
    con= conectar()
    cursor= con.cursor()
    cursor.execute("SELECT * FROM estudiantes")
    resultados = cursor.fetchall()

    print("Lista de estudiantes:")
    for fila in resultados:
        print(f"ID: {fila[0]}, Nombre: {fila[1]}, Edad: {fila[2]}, Carrera {fila[3]}")
    con.close

def actualizar_estudiante(id,nombre,edad,carrera):
    con = conectar()
    cursor=con.cursor()
    sql="UPDATE estudiantes SET nombre=%s, edad=%s, carrera=%s WHERE id=%s"
    valores = (nombre, edad, carrera, id)
    cursor.execute(sql,valores)
    con.commit()
    print("Estudiantes actualizados correctamente")
    con.close()

def eliminar_estudiante(id):
    con=conectar()
    cursor = con.cursor()
    sql = "DELETE FROM estudiantes  WHERE id = %s"
    cursor.execute(sql, (id,))
    con.commit()
    print("Estudiante eliminado.")
    con.close()

