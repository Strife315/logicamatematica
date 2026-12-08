# Retos de Lógica, Algoritmos y Simulación (`index.html`)

Colección de 5 ejercicios de lógica y algoritmos implementados originalmente en Python y reunidos en una aplicación web interactiva (`index.html`) con HTML, CSS y JavaScript sin dependencias externas.

## Contenido del proyecto

1. **Calculadora de Daño Pokémon**
   * Calcula el daño de un ataque mediante la fórmula:
     $$\text{daño} = 50 \times \left(\frac{\text{ataque}}{\text{defensa}}\right) \times \text{efectividad}$$
   * Tipos admitidos: **Agua**, **Fuego**, **Planta** y **Eléctrico**.
   * Multiplicadores de efectividad: `x2` (súper efectivo), `x1` (neutral) y `x0.5` (poco efectivo).
   * Valida que ataque y defensa estén en el rango `[1, 100]`.

2. **Batalla de la Tierra Media**
   * Enfrenta ejércitos formados por cantidades variables de razas del **Bien** y del **Mal**:
     * **Bien:** Pelosos (`1`), Sureños buenos (`2`), Enanos (`3`), Númenóreanos (`4`), Elfos (`5`).
     * **Mal:** Sureños malos (`2`), Orcos (`2`), Goblins (`2`), Huargos (`3`), Trolls (`5`).
   * Determina si gana el Bien, gana el Mal o hay empate según la suma total de puntos e integrantes.

3. **Tiempo entre juegos de *The Legend of Zelda***
   * Calcula los años completos, días restantes desde el último aniversario y días totales entre dos entregas seleccionadas, sin importar el orden en que se elijan.

4. **Conversor Binario a Decimal**
   * Convierte cadenas binarias (`0` y `1`) a base decimal sumando potencias de $2$ de derecha a izquierda ($2^0, 2^1, 2^2, \dots$) sin usar funciones directas de conversión de base.

5. **Quick Sort (*In-Place*)**
   * Ordena listas numéricas aplicando partición y recursividad de tipo *divide y vencerás*, mostrando el arreglo final y el trazado de particiones.

## Cómo usar `index.html`

1. Guarda el código HTML como `index.html` en una carpeta local.
2. Abre `index.html` directamente en cualquier navegador moderno (Chrome, Edge, Firefox, etc.).
3. Selecciona la pestaña del ejercicio que deseas probar, ajusta los parámetros o carga ejemplos rápidos y revisa el resultado en pantalla.

## Estructura sugerida del repositorio

```text
retos-algoritmos/
├── index.html
└── README.md