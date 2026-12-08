def calcular_dano_pokemon(tipo_atacante: str, tipo_defensor: str, ataque: int, defensa: int) -> float | str:
    # Normalizar entradas de texto (capitalizar para evitar errores por mayúsculas/minúsculas)
    atacante = tipo_atacante.strip().capitalize()
    defensor = tipo_defensor.strip().capitalize()

    tipos_validos = {"Agua", "Fuego", "Planta", "Eléctrico"}

    # 1. Validar tipos de Pokémon
    if atacante not in tipos_validos or defensor not in tipos_validos:
        return f"Error: Los tipos deben ser uno de los siguientes: {', '.join(tipos_validos)}."

    # 2. Validar rangos de ataque y defensa (1 a 100)
    if not (1 <= ataque <= 100) or not (1 <= defensa <= 100):
        return "Error: El ataque y la defensa deben ser valores entre 1 y 100."

    # 3. Matriz de efectividad (solo se definen x2 y x0.5; el resto será x1 por defecto)
    tabla_efectividad = {
        "Agua": {"Fuego": 2.0, "Agua": 0.5, "Planta": 0.5},
        "Fuego": {"Planta": 2.0, "Fuego": 0.5, "Agua": 0.5},
        "Planta": {"Agua": 2.0, "Planta": 0.5, "Fuego": 0.5},
        "Eléctrico": {"Agua": 2.0, "Eléctrico": 0.5, "Planta": 0.5}
    }

    # Obtener efectividad (1.0 si no está explícito en la tabla)
    efectividad = tabla_efectividad[atacante].get(defensor, 1.0)

    # 4. Calcular daño según la fórmula
    dano = 50 * (ataque / defensa) * efectividad
    
    return round(dano, 2)


# --- Ejemplos de uso ---
if __name__ == "__main__":
    print(f"Fuego vs Planta (Atq 80, Def 40): {calcular_dano_pokemon('Fuego', 'Planta', 80, 40)}")      # 200.0 (x2)
    print(f"Agua vs Planta (Atq 60, Def 50): {calcular_dano_pokemon('Agua', 'Planta', 60, 50)}")        # 30.0 (x0.5)
    print(f"Eléctrico vs Fuego (Atq 75, Def 75): {calcular_dano_pokemon('Eléctrico', 'Fuego', 75, 75)}")# 50.0 (x1)
    print(f"Error de rango: {calcular_dano_pokemon('Agua', 'Fuego', 120, 50)}")                         # Error