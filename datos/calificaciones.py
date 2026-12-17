
import sqlite3
import os

RUTA = os.path.join(os.path.dirname(__file__), "EduPro.db")


def conectar():
    return sqlite3.connect(RUTA)


def crear_tabla_calificaciones():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS actividades_calificaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            estudiante_id INTEGER NOT NULL,
            materia TEXT NOT NULL,
            trimestre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            actividad TEXT NOT NULL,
            nota REAL NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()


def guardar_calificacion(estudiante_id, materia, trimestre,
                         categoria, actividad, nota):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO actividades_calificaciones
        (estudiante_id, materia, trimestre, categoria, actividad, nota)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (estudiante_id, materia, trimestre,
          categoria, actividad, nota))

    conexion.commit()
    conexion.close()


def obtener_calificaciones(estudiante_id, materia, trimestre):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, categoria, actividad, nota
        FROM actividades_calificaciones
        WHERE estudiante_id = ?
        AND materia = ?
        AND trimestre = ?
        ORDER BY categoria, actividad
    """, (estudiante_id, materia, trimestre))

    resultados = cursor.fetchall()
    conexion.close()

    return resultados


def eliminar_calificacion(id_calificacion):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM actividades_calificaciones
        WHERE id = ?
    """, (id_calificacion,))

    conexion.commit()
    conexion.close()
