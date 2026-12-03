def evaluar_jornada(horas_dias):
    """Suma las horas de lunes a viernes y clasifica la jornada laboral."""
    total_horas = sum(horas_dias)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_reporte_jornadas(equipo):
    """Recorre la matriz del equipo y muestra el total de horas y su jornada."""
    print("=== REPORTE SEMANAL DE JORNADA LABORAL ===")
    print("-" * 55)

    for recurso in equipo:
        nombre = recurso[0]
        horas_dias = recurso[1:6]

        total_horas, clasificacion = evaluar_jornada(horas_dias)
        print(
            f"Recurso: {nombre} | Total horas: {total_horas} | Jornada: {clasificacion}"
        )


def main():
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
    equipo = [
        ["Ana Torres", 8, 8, 9, 8, 8],
        ["Carlos Ruiz", 10, 9, 8, 9, 8],
        ["Laura Gomez", 7, 8, 8, 7, 6],
        ["Pedro Diaz", 9, 9, 9, 9, 8],
    ]

    mostrar_reporte_jornadas(equipo)


if __name__ == "__main__":
    main()