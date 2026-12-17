
import streamlit as st

from datos.estudiantes import (
    crear_tabla,
    agregar_estudiante,
    obtener_estudiantes,
    eliminar_estudiante,
    editar_estudiante
)

from datos.asistencia import (
    crear_tabla_asistencia,
    guardar_asistencia,
    obtener_asistencias,
    obtener_asistencia_estudiante
)

from datos.calificaciones import (
    crear_tabla_calificaciones,
    guardar_calificacion,
    obtener_calificaciones,
    eliminar_calificacion
)

st.set_page_config(
    page_title="EduPro",
    page_icon="🎓",
    layout="wide"
)

# DISEÑO GENERAL
st.markdown("""
<style>
/* Flecha del menú lateral */
[data-testid="stSidebarCollapsedControl"] {
    opacity: 1 !important;
    visibility: visible !important;
    z-index: 999999 !important;
}

[data-testid="stSidebarCollapsedControl"] button {
    background: #2463A5 !important;
    color: white !important;
    opacity: 1 !important;
    width: 55px !important;
    height: 55px !important;
    min-width: 55px !important;
    border: 2px solid #142B4A !important;
    border-radius: 12px !important;
    box-shadow: 0 3px 8px rgba(0,0,0,0.3) !important;
}

[data-testid="stSidebarCollapsedControl"] svg {
    width: 32px !important;
    height: 32px !important;
    color: white !important;
    opacity: 1 !important;
    stroke: white !important;
}
[data-testid="stSidebarCollapsedControl"] button svg {
    width: 28px !important;
    height: 28px !important;
    color: white !important;
    stroke: white !important;
}
#MainMenu {
    display: none;
}

header[data-testid="stHeader"] {
    background: transparent;
}

footer {
    display: none;
}

[data-testid="stToolbar"] {
    visibility: visible !important;
    display: flex !important;
}

[data-testid="stSidebarCollapsedControl"] {
    visibility: visible !important;
    display: flex !important;
    opacity: 1 !important;
    color: #142B4A !important;
}
.stApp {
    background-color: #F3F6FA;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Textos principales */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp p,
.stApp label {
    color: #142B4A !important;
}

/* Menú lateral */
[data-testid="stSidebar"] {
    background-color: #142B4A;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: white !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: #203D60;
    padding: 12px;
    border-radius: 10px;
    margin-bottom: 8px;
    color: white !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #2463A5;
}

/* Botones */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #2463A5;
    color: white !important;
    border-radius: 10px;
    border: none;
    padding: 10px 18px;
    font-weight: 600;
}

/* Campos */
.stTextInput input,
.stNumberInput input {
    border-radius: 8px;
}

@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)
# CREAR TABLAS
crear_tabla()
crear_tabla_asistencia()
crear_tabla_calificaciones()


# ENCABEZADO
st.title("🎓 EduPro")
st.write("Sistema de Gestión Docente")


# MENÚ PRINCIPAL
st.sidebar.title("MENÚ PRINCIPAL")

opcion = st.sidebar.radio(
    "Selecciona una sección:",
    [
        "Inicio",
        "Estudiantes",
        "Asistencia",
        "Calificaciones",
        "Horarios",
        "Reportes"
    ]
)


# INICIO
if opcion == "Inicio":
    st.header("🏠 Panel principal")
    st.write("Bienvenido a EduPro.")


# ESTUDIANTES
elif opcion == "Estudiantes":

    st.header("👨‍🎓 Registro de estudiantes")

    cursos = [
        "Primero", "Segundo", "Tercero",
        "Cuarto", "Quinto", "Sexto",
        "Séptimo", "Octavo", "Noveno",
        "Décimo", "Primero de Bachillerato",
        "Segundo de Bachillerato",
        "Tercero de Bachillerato"
    ]

    # REGISTRAR ESTUDIANTE
    with st.container(border=True):

        st.subheader("➕ Registrar estudiante")

        with st.form("formulario_estudiante"):

            nombres = st.text_input(
                "Nombres",
                autocomplete="off"
            )

            apellidos = st.text_input("Apellidos")

            curso = st.selectbox("Curso", cursos)

            paralelo = st.selectbox(
                "Paralelo",
                ["A", "B", "C", "D"]
            )

            guardar = st.form_submit_button(
                "Guardar estudiante"
            )

    if guardar:

        if nombres.strip() and apellidos.strip():

            resultado = agregar_estudiante(
                nombres.strip(),
                apellidos.strip(),
                curso,
                paralelo
            )

            if resultado:
                st.success(
                    "¡Estudiante registrado correctamente!"
                )
                st.rerun()
            else:
                st.error(
                    "No se pudo registrar el estudiante."
                )

        else:
            st.warning("Completa todos los campos.")

    st.divider()

    # LISTA DE ESTUDIANTES
    with st.container(border=True):

        st.subheader("📋 Lista de estudiantes")

        estudiantes = obtener_estudiantes()

        if estudiantes:

            estudiante_seleccionado = st.selectbox(
                "Selecciona un estudiante:",
                estudiantes,
                format_func=lambda e:
                    f"{e[1]} {e[2]} - {e[3]} {e[4]}"
            )

            st.write("### ✏️ Editar estudiante")

            with st.form("editar_estudiante"):

                nombres_editados = st.text_input(
                    "Nombres",
                    value=estudiante_seleccionado[1]
                )

                apellidos_editados = st.text_input(
                    "Apellidos",
                    value=estudiante_seleccionado[2]
                )

                curso_editado = st.selectbox(
                    "Curso",
                    cursos,
                    index=cursos.index(
                        estudiante_seleccionado[3]
                    )
                )

                paralelo_editado = st.selectbox(
                    "Paralelo",
                    ["A", "B", "C", "D"],
                    index=["A", "B", "C", "D"].index(
                        estudiante_seleccionado[4]
                    )
                )

                guardar_cambios = st.form_submit_button(
                    "Guardar cambios"
                )

            if guardar_cambios:

                if (
                    nombres_editados.strip()
                    and apellidos_editados.strip()
                ):

                    resultado = editar_estudiante(
                        estudiante_seleccionado[0],
                        nombres_editados.strip(),
                        apellidos_editados.strip(),
                        curso_editado,
                        paralelo_editado
                    )

                    if resultado:
                        st.success(
                            "Estudiante actualizado correctamente."
                        )
                        st.rerun()
                    else:
                        st.error(
                            "No se pudieron guardar los cambios."
                        )

                else:
                    st.warning("Completa todos los campos.")

            if st.button("🗑️ Eliminar estudiante"):

                eliminar_estudiante(
                    estudiante_seleccionado[0]
                )

                st.success("Estudiante eliminado.")
                st.rerun()

        else:
            st.info(
                "Todavía no hay estudiantes registrados."
            )


# ASISTENCIA
elif opcion == "Asistencia":

    st.header("📅 Control de asistencia")

    estudiantes = obtener_estudiantes()

    if estudiantes:

        cursos = [
            "Primero", "Segundo", "Tercero",
            "Cuarto", "Quinto", "Sexto",
            "Séptimo", "Octavo", "Noveno",
            "Décimo", "Primero de Bachillerato",
            "Segundo de Bachillerato",
            "Tercero de Bachillerato"
        ]

        curso = st.selectbox(
            "Selecciona el curso:",
            cursos
        )

        paralelo = st.selectbox(
            "Selecciona el paralelo:",
            ["A", "B", "C", "D"]
        )

        fecha = st.date_input(
            "Fecha de asistencia"
        )

        grupo = [
            e for e in estudiantes
            if e[3] == curso and e[4] == paralelo
        ]

        if grupo:

            st.subheader(
                f"Lista de {curso} - {paralelo}"
            )

            estados = [
                "Presente",
                "Ausente",
                "Atrasado"
            ]

            with st.form("formulario_asistencia"):

                registros = {}

                for estudiante in grupo:

                    nombre = (
                        f"{estudiante[1]} {estudiante[2]}"
                    )

                    estado_actual = (
                        obtener_asistencia_estudiante(
                            estudiante[0],
                            str(fecha)
                        )
                    )

                    registros[estudiante[0]] = st.selectbox(
                        nombre,
                        estados,
                        index=estados.index(estado_actual),
                        key=f"asistencia_{estudiante[0]}_{fecha}"
                    )

                guardar = st.form_submit_button(
                    "Guardar asistencia"
                )

            if guardar:

                for estudiante_id, estado in registros.items():

                    guardar_asistencia(
                        estudiante_id,
                        str(fecha),
                        estado
                    )

                st.success(
                    "¡Asistencia guardada correctamente!"
                )

                st.rerun()

            st.divider()

            st.subheader("📖 Historial de asistencia")

            fecha_historial = st.date_input(
                "Consultar fecha:",
                key="fecha_historial"
            )

            historial = obtener_asistencias(
                str(fecha_historial)
            )

            if historial:

                st.dataframe(
                    historial,
                    hide_index=True,
                    use_container_width=True
                )

            else:
                st.info(
                    "No hay asistencias registradas para esta fecha."
                )

        else:
            st.info(
                "No hay estudiantes registrados en este curso y paralelo."
            )

    else:
        st.info("Primero debes registrar estudiantes.")


# CALIFICACIONES
elif opcion == "Calificaciones":

    st.header("📚 Registro de calificaciones")

    estudiantes = obtener_estudiantes()

    if estudiantes:

        cursos = [
            "Primero", "Segundo", "Tercero",
            "Cuarto", "Quinto", "Sexto",
            "Séptimo", "Octavo", "Noveno",
            "Décimo", "Primero de Bachillerato",
            "Segundo de Bachillerato",
            "Tercero de Bachillerato"
        ]

        materias = [
            "Matemáticas",
            "Lengua y Literatura",
            "Ciencias Naturales",
            "Estudios Sociales",
            "Inglés",
            "Educación Física",
            "Educación Cultural y Artística"
        ]

        categorias = {
            "Trabajo grupal": 0.25,
            "Trabajo individual": 0.25,
            "Tareas y aportes": 0.20,
            "Proyecto interdisciplinar": 0.15,
            "Examen o evaluación sumativa": 0.15
        }

        curso = st.selectbox(
            "Selecciona el curso:",
            cursos
        )

        paralelo = st.selectbox(
            "Selecciona el paralelo:",
            ["A", "B", "C", "D"],
            key="paralelo_calificaciones"
        )

        grupo = [
            e for e in estudiantes
            if e[3] == curso and e[4] == paralelo
        ]

        if grupo:

            estudiante = st.selectbox(
                "Selecciona al estudiante:",
                grupo,
                format_func=lambda e: f"{e[1]} {e[2]}",
                key="estudiante_calificaciones"
            )

            trimestre = st.selectbox(
                "Selecciona el trimestre:",
                [
                    "Primer trimestre",
                    "Segundo trimestre",
                    "Tercer trimestre"
                ]
            )

            materia = st.selectbox(
                "Selecciona la materia:",
                materias
            )

            st.divider()

            st.subheader("📝 Registrar actividad")

            categoria = st.selectbox(
                "Categoría:",
                list(categorias.keys())
            )

            actividad = st.text_input(
                "Nombre de la actividad:",
                placeholder="Ejemplo: Taller de fracciones"
            )

            nota = st.number_input(
                "Calificación (0 a 10):",
                min_value=0.0,
                max_value=10.0,
                value=0.0,
                step=0.1,
                key="nueva_nota_actividad"
            )

            if st.button("💾 Guardar actividad"):

                if actividad.strip():

                    guardar_calificacion(
                        estudiante[0],
                        materia,
                        trimestre,
                        categoria,
                        actividad.strip(),
                        nota
                    )

                    st.success(
                        "¡Actividad guardada correctamente!"
                    )

                    st.rerun()

                else:
                    st.warning(
                        "Escribe el nombre de la actividad."
                    )

            st.divider()

            st.subheader("📋 Actividades registradas")

            notas_guardadas = obtener_calificaciones(
                estudiante[0],
                materia,
                trimestre
            )

            if notas_guardadas:

                st.dataframe(
                    [
                        {
                            "Categoría": cat,
                            "Actividad": act,
                            "Nota": nota
                        }
                        for id_nota, cat, act, nota
                        in notas_guardadas
                    ],
                    hide_index=True,
                    use_container_width=True
                )

                st.subheader("🗑️ Eliminar actividad")

                actividad_eliminar = st.selectbox(
                    "Selecciona la actividad que deseas eliminar:",
                    notas_guardadas,
                    format_func=lambda n: (
                        f"{n[2]} - {n[1]} - Nota: {n[3]}"
                    ),
                    key="actividad_eliminar"
                )

                if st.button("Eliminar calificación"):

                    eliminar_calificacion(
                        actividad_eliminar[0]
                    )

                    st.success(
                        "Actividad eliminada correctamente."
                    )

                    st.rerun()

            else:
                st.info(
                    "Todavía no hay actividades registradas."
                )

            st.divider()

            st.subheader("📊 Promedio por categorías")

            promedios = {}

            for cat, porcentaje in categorias.items():

                notas_categoria = [
                    n[3] for n in notas_guardadas
                    if n[1] == cat
                ]

                if notas_categoria:

                    promedio_categoria = (
                        sum(notas_categoria)
                        / len(notas_categoria)
                    )

                    promedios[cat] = promedio_categoria

                    st.write(
                        f"**{cat} ({porcentaje * 100:.0f}%):** "
                        f"{promedio_categoria:.2f}/10"
                    )

                else:

                    st.write(
                        f"**{cat} ({porcentaje * 100:.0f}%):** "
                        "Pendiente"
                    )

            st.divider()

            st.subheader("🎓 Nota final del trimestre")

            if len(promedios) == len(categorias):

                nota_final = sum(
                    promedios[cat] * porcentaje
                    for cat, porcentaje in categorias.items()
                )

                st.metric(
                    "Promedio de la materia",
                    f"{nota_final:.2f}/10"
                )

            else:

                faltantes = [
                    cat for cat in categorias
                    if cat not in promedios
                ]

                st.warning(
                    "La nota final estará disponible cuando "
                    "registres actividades en todas las categorías."
                )

                st.write("Categorías pendientes:")

                for cat in faltantes:
                    st.write(f"- {cat}")

        else:

            st.info(
                "No hay estudiantes registrados en este curso y paralelo."
            )

    else:
        st.info("Primero debes registrar estudiantes.")


# HORARIOS
elif opcion == "Horarios":

    st.header("🕒 Horarios")

    st.info(
        "Próximamente construiremos este módulo."
    )


# REPORTES
elif opcion == "Reportes":

    st.header("📊 Reportes")

    st.info(
        "Próximamente construiremos este módulo."
    )
