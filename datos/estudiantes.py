
import sqlite3
import os

RUTA = os.path.join(os.path.dirname(__file__), "EduPro.db")


def conectar():
    return sqlite3.connect(RUTA)


def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombres TEXT NOT NULL,
            apellidos TEXT NOT NULL,
            curso TEXT NOT NULL,
            paralelo TEXT NOT NULL,
            UNIQUE(nombres, apellidos, curso, paralelo)
        )
    """)

    conexion.commit()
    conexion.close()


def agregar_estudiante(nombres, apellidos, curso, paralelo):
    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            INSERT INTO estudiantes
            (nombres, apellidos, curso, paralelo)
            VALUES (?, ?, ?, ?)
        """, (nombres, apellidos, curso, paralelo))

        conexion.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conexion.close()


def obtener_estudiantes():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombres, apellidos, curso, paralelo
        FROM estudiantes
        ORDER BY apellidos
    """)

    estudiantes = cursor.fetchall()
    conexion.close()

    return estudiantes


def eliminar_estudiante(id_estudiante):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM estudiantes WHERE id = ?",
        (id_estudiante,)
    )

    conexion.commit()
    conexion.close()
def editar_estudiante(id_estudiante, nombres, apellidos, curso, paralelo):
    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            UPDATE estudiantes
            SET nombres = ?, apellidos = ?, curso = ?, paralelo = ?
            WHERE id = ?
        """, (nombres, apellidos, curso, paralelo, id_estudiante))

        conexion.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conexion.close()
