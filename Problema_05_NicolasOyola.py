"""Fase 5 - Problema 5: horas trabajadas y jornada semanal.

Cada fila contiene el nombre y las horas de lunes a viernes.
Los datos son ejemplos numéricos. No requiere paquetes adicionales.
"""

LIMITE_HORAS = 40

HORAS_TRABAJADAS = [
    ["Nicolás", 8, 8, 8, 8, 8],
    ["Ana", 9, 9, 9, 9, 9],
    ["Luis", 7, 7, 7, 7, 7],
    ["Marta", 8, 8, 8, 8, 9],
]


def calcular_jornada(horas):
    """Recibe las cinco horas diarias y retorna total y clasificación."""
    total = 0

    for horas_dia in horas:
        total += horas_dia

    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def main():
    """Recorre la matriz y muestra los resultados de las cuatro personas."""
    print("INFORME DE HORAS SEMANALES")

    for persona in HORAS_TRABAJADAS:
        nombre = persona[0]
        horas = persona[1:]
        total, clasificacion = calcular_jornada(horas)

        print(f"{nombre}: {total} horas - {clasificacion}")


if __name__ == "__main__":
    main()
