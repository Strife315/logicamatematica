def binario_a_decimal(binario: str) -> int:
    # Limpiar espacios en blanco
    binario = binario.strip()

    # Validar que la cadena no esté vacía y solo contenga '0' y '1'
    if not binario or any(digito not in ("0", "1") for digito in binario):
        raise ValueError("Entrada inválida: el número debe contener únicamente dígitos 0 y 1.")

    decimal = 0
    potencia = 0

    # Recorrer la cadena de derecha a izquierda
    for digito in reversed(binario):
        if digito == "1":
            decimal += 2 ** potencia
        potencia += 1

    return decimal


# --- Ejemplos de uso ---
if __name__ == "__main__":
    pruebas = ["0", "1", "1010", "11111111", "10010110"]

    for b in pruebas:
        print(f"Binario: {b} -> Decimal: {binario_a_decimal(b)}")