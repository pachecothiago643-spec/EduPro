import sqlite3
import os

RUTA = os.path.join(os.path.dirname(__file__), "EduPro.db")


def conectar():
    return sqlite3.connect(RUTA)


def crear_tabla_asistencia():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS asistencias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            estudiante_id INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            estado TEXT NOT NULL,
            UNIQUE(estudiante_id, fecha)
        )
    """)

    conexion.commit()
    conexion.close()


def guardar_asistencia(estudiante_id, fecha, estado):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO asistencias (estudiante_id, fecha, estado)
        VALUES (?, ?, ?)
        ON CONFLICT(estudiante_id, fecha)
        DO UPDATE SET estado = excluded.estado
    """, (estudiante_id, fecha, estado))

    conexion.commit()
    conexion.close()


def obtener_asistencias(fecha):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT estudiantes.nombres,
               estudiantes.apellidos,
               estudiantes.curso,
               estudiantes.paralelo,
               asistencias.estado
        FROM asistencias
        INNER JOIN estudiantes
        ON asistencias.estudiante_id = estudiantes.id
        WHERE asistencias.fecha = ?
        ORDER BY estudiantes.apellidos
    """, (fecha,))

    resultados = cursor.fetchall()
    conexion.close()

    return resultados
def obtener_asistencia_estudiante(estudiante_id, fecha):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT estado
        FROM asistencias
        WHERE estudiante_id = ? AND fecha = ?
    """, (estudiante_id, fecha))

    resultado = cursor.fetchone()
    conexion.close()

    if resultado:
        return resultado[0]

    return "Presente"
