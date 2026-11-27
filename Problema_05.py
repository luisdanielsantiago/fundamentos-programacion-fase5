DATOS_HORAS = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 9, 9, 9],
    ["Marta", 8, 7, 8, 7, 8],
    ["Carlos", 8, 8, 9, 8, 9]
]
def calcular_jornada(recurso):
    total_horas = sum(recurso[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion

def mostrar_reporte(datos):
    print("\n===== REPORTE DE HORAS LABORALES =====")

    for recurso in datos:
        total, clasificacion = calcular_jornada(recurso)

        print("\nRecurso:", recurso[0])
        print("Total de horas semanales:", total)
        print("Clasificación:", clasificacion)
def main():
        mostrar_reporte(DATOS_HORAS)


main()