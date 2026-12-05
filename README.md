# Sistema de Modulación en Amplitud (AM)

## Descripción
Este proyecto implementa una simulación de modulación en amplitud (AM) utilizando Python. Su propósito es analizar el comportamiento de una señal modulada bajo diferentes condiciones de comunicación.

## Objetivos
- Generar señales de información y portadora.
- Implementar modulación AM.
- Analizar señales en el dominio del tiempo y la frecuencia.
- Evaluar los efectos del ruido, la distorsión y la atenuación.

## Herramientas utilizadas
- Python 3
- NumPy
- SciPy
- Matplotlib
- Visual Studio Code

## Parámetros de simulación
- Frecuencia de información: 100 Hz.
- Frecuencia portadora: 5000 Hz.
- Frecuencia de muestreo: 100000 Hz.
- Índice de modulación: 0.7.

## Pruebas realizadas
1. Generación de señales.
2. Modulación en amplitud.
3. Análisis de frecuencia.
4. Incorporación de ruido.
5. Simulación de distorsión.
6. Simulación de atenuación.

## Ejecución
Instalar las bibliotecas necesarias:

```bash
python -m pip install numpy scipy matplotlib
```

Ejecutar el programa:

```bash
python modulacion_am.py
```

Las gráficas se guardan automáticamente en la carpeta `resultados`.

## Autor
Proyecto académico desarrollado para la actividad de Implementación y análisis de un sistema de modulación en amplitud.
