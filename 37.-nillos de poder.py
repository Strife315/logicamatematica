from enum import Enum


class RazaBondadosa(Enum):
    PELOSOS = 1
    SURENOS_BUENOS = 2
    ENANOS = 3
    NUMENOREANOS = 4
    ELFOS = 5


class RazaMalvada(Enum):
    SURENOS_MALOS = 2
    ORCOS = 2
    GOBLINS = 2
    HUARGOS = 3
    TROLLS = 5


def calcular_batalla(
    ejercito_bien: dict[RazaBondadosa, int],
    ejercito_mal: dict[RazaMalvada, int],
) -> str:
    # Validar que no haya cantidades negativas
    for raza, cantidad in ejercito_bien.items():
        if cantidad < 0:
            raise ValueError(f"La cantidad de {raza.name} no puede ser negativa.")

    for raza, cantidad in ejercito_mal.items():
        if cantidad < 0:
            raise ValueError(f"La cantidad de {raza.name} no puede ser negativa.")

    # Calcular puntuación total y número de integrantes de cada ejército
    puntos_bien = sum(raza.value * cantidad for raza, cantidad in ejercito_bien.items())
    integrantes_bien = sum(ejercito_bien.values())

    puntos_mal = sum(raza.value * cantidad for raza, cantidad in ejercito_mal.items())
    integrantes_mal = sum(ejercito_mal.values())

    # Determinar el ganador
    if puntos_bien > puntos_mal:
        resultado = "Gana el BIEN"
    elif puntos_mal > puntos_bien:
        resultado = "Gana el MAL"
    else:
        resultado = "EMPATE"

    return (
        f"{resultado} | "
        f"Bien: {puntos_bien} pts ({integrantes_bien} integrantes) vs. "
        f"Mal: {puntos_mal} pts ({integrantes_mal} integrantes)"
    )


# --- Ejemplos de uso ---
if __name__ == "__main__":
    # 1 Peloso (1) vs 1 Orco (2) -> Gana el MAL
    print(calcular_batalla({RazaBondadosa.PELOSOS: 1}, {RazaMalvada.ORCOS: 1}))

    # 2 Pelosos (2) vs 1 Orco (2) -> EMPATE
    print(calcular_batalla({RazaBondadosa.PELOSOS: 2}, {RazaMalvada.ORCOS: 1}))

    # 3 Pelosos (3) vs 1 Orco (2) -> Gana el BIEN
    print(calcular_batalla({RazaBondadosa.PELOSOS: 3}, {RazaMalvada.ORCOS: 1}))

    # Batalla combinada con múltiples razas
    ejercito_luz = {
        RazaBondadosa.ELFOS: 3,         # 15
        RazaBondadosa.ENANOS: 4,        # 12
        RazaBondadosa.PELOSOS: 5,       # 5
    }  # Total: 32 pts, 12 integrantes

    ejercito_oscuridad = {
        RazaMalvada.ORCOS: 6,           # 12
        RazaMalvada.HUARGOS: 4,         # 12
        RazaMalvada.TROLLS: 2,          # 10
    }  # Total: 34 pts, 12 integrantes

    print(calcular_batalla(ejercito_luz, ejercito_oscuridad))