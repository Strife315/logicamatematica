from datetime import date

# Catálogo de títulos seleccionados con su fecha exacta de lanzamiento
FECHAS_ZELDA: dict[str, date] = {
    "The Legend of Zelda": date(1986, 2, 21),
    "Ocarina of Time": date(1998, 11, 21),
    "Breath of the Wild": date(2017, 3, 3),
    "Tears of the Kingdom": date(2023, 5, 12),
}


def calcular_tiempo_entre_juegos(juego_1: str, juego_2: str) -> str:
    if juego_1 not in FECHAS_ZELDA or juego_2 not in FECHAS_ZELDA:
        disponibles = ", ".join(FECHAS_ZELDA.keys())
        return f"Error: Juego no encontrado. Títulos disponibles: {disponibles}."

    fecha_1 = FECHAS_ZELDA[juego_1]
    fecha_2 = FECHAS_ZELDA[juego_2]

    # Ordenar cronológicamente para que la diferencia siempre sea positiva
    inicio, fin = sorted((fecha_1, fecha_2))

    # Calcular años completos transcurridos
    anos = fin.year - inicio.year
    if (fin.month, fin.day) < (inicio.month, inicio.day):
        anos -= 1

    # Calcular días restantes desde el último aniversario
    ultimo_aniversario = date(inicio.year + anos, inicio.month, inicio.day)
    dias_restantes = (fin - ultimo_aniversario).days

    # Total de días absolutos entre ambas fechas
    total_dias = (fin - inicio).days

    return (
        f"Entre '{juego_1}' ({fecha_1}) y '{juego_2}' ({fecha_2}) han pasado: "
        f"{anos} años y {dias_restantes} días ({total_dias} días en total)."
    )


# --- Ejemplos de uso ---
if __name__ == "__main__":
    print(calcular_tiempo_entre_juegos("Breath of the Wild", "Tears of the Kingdom"))
    print(calcular_tiempo_entre_juegos("The Legend of Zelda", "Ocarina of Time"))
    print(calcular_tiempo_entre_juegos("The Legend of Zelda", "Tears of the Kingdom"))