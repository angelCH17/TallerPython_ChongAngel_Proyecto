# Taller Python para la Ciencia, Tecnología e Ingeniería

Este repositorio contiene la práctica del taller realizada en Google Colab
y adaptada a un proyecto ejecutable desde un IDE (por ejemplo, PyCharm).

## Contenido

- `src/`
  - `main.py`: script principal con ejemplos de entrada/salida,
    operaciones aritméticas, uso de funciones y llamadas a utilidades
    de análisis de datos.
  - `funciones.py`: módulo con funciones auxiliares que implementan
    la lógica mostrada en el taller (promedios, operaciones, ejemplos
    con `numpy`, `pandas` y `matplotlib`).
- `data/`
  - `datos.csv`: archivo de ejemplo con calificaciones para probar
    las funciones de análisis de datos.
  - `evolucion_alumno_1.png`: se genera al ejecutar `main.py`.
- `notebooks/`
  - `TallerPython_ChongAngel.ipynb`: cuaderno con todos los ejemplos
    del taller, listo para ejecutarse en Google Colab o Jupyter.
- `docs/`
  - (Opcional) Documentación adicional del proyecto.

## Requisitos

Los principales paquetes utilizados son:

- `numpy`
- `pandas`
- `matplotlib`

Para instalarlos, puedes ejecutar:

```bash
pip install -r requirements.txt
```

## Cómo ejecutar el proyecto

1. Clona el repositorio.
2. Crea y activa un entorno virtual (opcional pero recomendado).
3. Instala las dependencias con:

   ```bash
   pip install -r requirements.txt
   ```

4. Desde tu IDE o desde la terminal, ejecuta:

   ```bash
   python src/main.py
   ```

Esto mostrará en la consola los ejemplos de operaciones, promedios,
análisis de calificaciones y los datos de temperatura vs tiempo.

## Créditos

Proyecto basado en el taller **"Python para la Ciencia, Tecnología e Ingeniería"**.
Alumno: Ángel Chong.
