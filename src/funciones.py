"""Funciones de apoyo para el taller
"Python para la Ciencia, Tecnología e Ingeniería".

Este módulo concentra ejemplos sencillos de:
- Entrada y salida de datos.
- Operaciones aritméticas.
- Estructuras de control.
- Uso de numpy, pandas y matplotlib en contextos
  relacionados con ciencia e ingeniería.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def saludo_basico(nombre: str, carrera: str) -> None:
    """Imprime un saludo formateado.

    Parámetros
    ----------
    nombre : str
        Nombre de la persona.
    carrera : str
        Carrera a la que pertenece.
    """
    print(f"Hola {nombre}, bienvenido(a) a la carrera de {carrera}.")


def menu_operaciones(x: float, y: float, operacion: int) -> float:
    """Realiza una operación aritmética básica sobre dos números.

    Parámetros
    ----------
    x, y : float
        Números sobre los que se harán las operaciones.
    operacion : int
        1 = suma, 2 = resta, 3 = multiplicación, 4 = división.

    Regresa
    -------
    float
        Resultado de la operación.
    """
    if operacion == 1:
        return x + y
    elif operacion == 2:
        return x - y
    elif operacion == 3:
        return x * y
    elif operacion == 4:
        return x / y
    else:
        raise ValueError("Operación no válida (usa 1, 2, 3 o 4).")


def calcular_promedio(lista):
    """Calcula el promedio de una lista de números."""
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)


def ejemplo_potencia_electrica(voltajes, corrientes):
    """Ejemplo con numpy: calcula potencias eléctricas P = V * I.

    Parámetros
    ----------
    voltajes, corrientes : array-like
        Listas o arreglos con los valores de voltaje y corriente.

    Regresa
    -------
    np.ndarray
        Arreglo con las potencias calculadas.
    """ 
    v = np.array(voltajes)
    i = np.array(corrientes)
    potencias = v * i
    return potencias


def cargar_datos_calificaciones(ruta_csv: str) -> pd.DataFrame:
    """Carga un archivo CSV con calificaciones usando pandas.

    La ruta se interpreta relativa al directorio del proyecto.

    Parámetros
    ----------
    ruta_csv : str
        Ruta del archivo CSV, por ejemplo 'data/datos.csv'.

    Regresa
    -------
    pd.DataFrame
        DataFrame con las calificaciones.
    """ 
    path = Path(ruta_csv)
    if not path.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta_csv}")
    df = pd.read_csv(path)
    return df


def resumen_parcial_1(df: pd.DataFrame) -> None:
    """Imprime estadísticas básicas del Parcial 1."""
    print("Promedio Parcial 1:", df["Parcial 1"].mean())
    print("Mínimo Parcial 1:", df["Parcial 1"].min())
    print("Máximo Parcial 1:", df["Parcial 1"].max())


def graficar_evolucion_alumno(df: pd.DataFrame, alumno_id: int, salida_png: str = None) -> None:
    """Grafica la evolución de las calificaciones de un alumno.

    Parámetros
    ----------
    df : DataFrame
        DataFrame que contiene al menos las columnas:
        'ID', 'Parcial 1', 'Parcial 2', 'Parcial 3'.
    alumno_id : int
        Identificador del alumno a graficar.
    salida_png : str, opcional
        Si se especifica, guarda la gráfica en ese archivo PNG.
    """ 
    fila = df[df["ID"] == alumno_id][["Parcial 1", "Parcial 2", "Parcial 3"]].iloc[0]
    parciales = ["Parcial 1", "Parcial 2", "Parcial 3"]

    plt.plot(parciales, fila.values)
    plt.ylim(0, 100)
    plt.ylabel("Calificación")
    plt.title(f"Evolución del alumno ID {alumno_id}")
    plt.grid(True)

    if salida_png:
        plt.savefig(salida_png, bbox_inches="tight")
    plt.close()


def ejemplo_temperatura_tiempo():
    """Genera un ejemplo de tiempo vs temperatura y regresa las listas.

    Esta función imita una pequeña práctica de ingeniería
    donde se monitorea la temperatura a lo largo del tiempo.
    """ 
    tiempo = [1, 4, 6, 8, 10, 12]
    temperatura = [20, 23, 27, 25, 23, 19]
    return tiempo, temperatura
