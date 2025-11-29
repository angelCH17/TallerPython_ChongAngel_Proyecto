"""Script principal del proyecto del taller
"Python para la Ciencia, Tecnología e Ingeniería".

Este archivo está pensado para ejecutarse desde un IDE
(por ejemplo, PyCharm, VS Code, etc.).
"""

from funciones import (
    saludo_basico,
    menu_operaciones,
    calcular_promedio,
    ejemplo_potencia_electrica,
    cargar_datos_calificaciones,
    resumen_parcial_1,
    graficar_evolucion_alumno,
    ejemplo_temperatura_tiempo,
)


def main():
    print("=== Taller Python: Ciencia, Tecnología e Ingeniería ===\n")

    # 1. Ejemplo de entrada / salida básica
    saludo_basico("Ángel", "Ingeniería en Sistemas Computacionales")

    # 2. Operaciones aritméticas simples
    x = 9
    y = 15
    resultado_suma = menu_operaciones(x, y, 1)
    print(f"Suma de {x} + {y} = {resultado_suma}")

    # 3. Promedio con una lista de calificaciones
    calif = [4, 6, 9, 7, 5]
    prom = calcular_promedio(calif)
    print(f"Promedio de {calif} = {prom:.2f}")

    # 4. Ejemplo de ciencia/ingeniería con numpy
    voltajes = [5, 5, 5, 5]
    corrientes = [1, 2, 3, 4]
    potencias = ejemplo_potencia_electrica(voltajes, corrientes)
    print("Potencias eléctricas (P = V * I):", potencias)

    # 5. Ejemplo de análisis de datos con pandas
    try:
        df = cargar_datos_calificaciones("data/datos.csv")
        print("\nPrimeras filas del archivo de calificaciones:")
        print(df.head())
        print()
        resumen_parcial_1(df)
        # Graficamos la evolución del alumno con ID 1
        graficar_evolucion_alumno(df, alumno_id=1, salida_png="data/evolucion_alumno_1.png")
        print("Se ha generado la gráfica 'data/evolucion_alumno_1.png'.")
    except FileNotFoundError as exc:
        print("\n[AVISO] No se encontró 'data/datos.csv'.", exc)

    # 6. Ejemplo de lista de temperaturas
    tiempo, temperatura = ejemplo_temperatura_tiempo()
    print("\nEjemplo de temperatura vs tiempo:")
    for t, temp in zip(tiempo, temperatura):
        print(f"t = {t} h -> T = {temp} °C")


if __name__ == "__main__":
    main()
