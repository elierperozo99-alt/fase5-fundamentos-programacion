"""
Nombre del estudiante: Elier Eduardo Perozo Perozo
Grupo: 213022_74
Programa: Ingeniería de Sistemas
Evaluación Final POA - Fase 5
Problema: 5 - Horas trabajadas y clasificación de jornada laboral
"""

UMBRAL_HORAS_SEMANALES = 40


def calcular_horas_y_clasificacion(horas_diarias):
    """
    Calcula el total de horas semanales y clasifica la jornada laboral.
    Retorna una tupla: (total_horas, clasificacion).
    """
    total_horas = sum(horas_diarias)
    if total_horas > UMBRAL_HORAS_SEMANALES:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total_horas, clasificacion


def procesar_jornadas(matriz_recursos):
    """Procesa la matriz de recursos y genera la lista de resultados."""
    resultados = []
    for fila in matriz_recursos:
        nombre = fila[0]
        horas_semana = fila[1:6]
        total_horas, clasificacion = calcular_horas_y_clasificacion(horas_semana)
        resultados.append((nombre, total_horas, clasificacion))
    return resultados


def mostrar_reporte(resultados):
    """Muestra en consola el reporte de horas semanales y clasificación por recurso."""
    print("\n========================================================")
    print("       REPORTE SEMANAL DE JORNADA LABORAL (LUN-VIE)     ")
    print("========================================================")
    for nombre, total_horas, clasificacion in resultados:
        print(f"Recurso: {nombre:<20} | Total horas: {total_horas:>5} | Jornada: {clasificacion}")


def main():
    """Función principal con matriz inicial de 4 recursos."""
    # Formato: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    recursos_semana = [
        ["Ana Gómez", 8, 8, 9, 8, 8],
        ["Carlos Ruiz", 9, 9, 8, 9, 8],
        ["Laura Pérez", 8, 8, 8, 8, 8],
        ["Diego Torres", 10, 8, 9, 8, 7],
    ]

    resultados = procesar_jornadas(recursos_semana)
    mostrar_reporte(resultados)


if __name__ == "__main__":
    main()