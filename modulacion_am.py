
# ============================================================
# PROYECTO: IMPLEMENTACION Y ANALISIS DE MODULACION AM
# Lenguaje: Python
# Bibliotecas: NumPy, SciPy y Matplotlib
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from pathlib import Path

# Crear carpeta para guardar las graficas
carpeta = Path("resultados")
carpeta.mkdir(exist_ok=True)

# ------------------------------------------------------------
# 1. DEFINICION DE PARAMETROS
# ------------------------------------------------------------

fs = 100000          # Frecuencia de muestreo
fm = 100             # Frecuencia de la informacion
fc = 5000            # Frecuencia de la portadora
Ac = 1               # Amplitud de la portadora
mu = 0.7             # Indice de modulacion
duracion = 0.05      # Duracion de la simulacion

t = np.arange(0, duracion, 1/fs)

# ------------------------------------------------------------
# 2. GENERACION DE LAS SEÑALES
# ------------------------------------------------------------

# Señal de informacion
mensaje = np.cos(2 * np.pi * fm * t)

# Señal portadora
portadora = Ac * np.cos(2 * np.pi * fc * t)

# ------------------------------------------------------------
# 3. MODULACION EN AMPLITUD
# ------------------------------------------------------------

senal_am = Ac * (1 + mu * mensaje) * np.cos(2 * np.pi * fc * t)

# ------------------------------------------------------------
# 4. GRAFICA DE LAS SEÑALES ORIGINALES Y MODULADA
# ------------------------------------------------------------

fig, ax = plt.subplots(3, 1, figsize=(11, 9))

ax[0].plot(t, mensaje)
ax[0].set_title("Señal de informacion")
ax[0].set_xlabel("Tiempo (s)")
ax[0].set_ylabel("Amplitud")
ax[0].grid()

ax[1].plot(t[:1000], portadora[:1000])
ax[1].set_title("Señal portadora")
ax[1].set_xlabel("Tiempo (s)")
ax[1].set_ylabel("Amplitud")
ax[1].grid()

ax[2].plot(t[:1000], senal_am[:1000])
ax[2].set_title("Señal modulada AM")
ax[2].set_xlabel("Tiempo (s)")
ax[2].set_ylabel("Amplitud")
ax[2].grid()

plt.tight_layout()
plt.savefig(carpeta / "01_senales_originales.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 5. ANALISIS EN EL DOMINIO DE LA FRECUENCIA
# ------------------------------------------------------------

frecuencias, potencia = signal.periodogram(
    senal_am, fs, scaling="spectrum"
)

plt.figure(figsize=(11, 5))
plt.plot(frecuencias, 10 * np.log10(potencia + 1e-15))
plt.xlim(0, 8000)
plt.title("Espectro de frecuencia de la señal AM")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Potencia (dB)")
plt.grid()
plt.tight_layout()
plt.savefig(carpeta / "02_espectro_frecuencia.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 6. ANALISIS DEL RUIDO
# ------------------------------------------------------------

np.random.seed(42)

ruido = np.random.normal(0, 0.25, len(t))
senal_ruidosa = senal_am + ruido

plt.figure(figsize=(11, 5))
plt.plot(t[:1000], senal_am[:1000], label="Señal original")
plt.plot(t[:1000], senal_ruidosa[:1000],
         label="Señal con ruido", alpha=0.7)
plt.title("Comparacion de señal AM con ruido")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig(carpeta / "03_efecto_ruido.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 7. ANALISIS DE DISTORSION
# ------------------------------------------------------------

# Simulacion de distorsion por recorte de amplitud
senal_distorsionada = np.clip(senal_am, -0.65, 0.65)

plt.figure(figsize=(11, 5))
plt.plot(t[:1000], senal_am[:1000], label="Señal original")
plt.plot(t[:1000], senal_distorsionada[:1000],
         label="Señal distorsionada")
plt.title("Efecto de la distorsion en la señal AM")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig(carpeta / "04_efecto_distorsion.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 8. ANALISIS DE ATENUACION
# ------------------------------------------------------------

factor_atenuacion = 0.4
senal_atenuada = senal_am * factor_atenuacion

plt.figure(figsize=(11, 5))
plt.plot(t[:1000], senal_am[:1000], label="Señal original")
plt.plot(t[:1000], senal_atenuada[:1000],
         label="Señal atenuada")
plt.title("Efecto de la atenuacion en la señal AM")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig(carpeta / "05_efecto_atenuacion.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 9. RESULTADOS DE LA SIMULACION
# ------------------------------------------------------------

print("\n========================================")
print(" SISTEMA DE MODULACION AM")
print("========================================")

print("Frecuencia de informacion:", fm, "Hz")
print("Frecuencia portadora:", fc, "Hz")
print("Indice de modulacion:", mu)
print("Frecuencia de muestreo:", fs, "Hz")

print("\nPRUEBAS REALIZADAS:")
print("1. Generacion de señales.")
print("2. Modulación en amplitud.")
print("3. Analisis de frecuencia.")
print("4. Incorporacion de ruido.")
print("5. Simulacion de distorsion.")
print("6. Simulacion de atenuacion.")

print("\nGraficas guardadas en la carpeta resultados.")
print("SIMULACION FINALIZADA CORRECTAMENTE")
print("========================================")

plt.show()
