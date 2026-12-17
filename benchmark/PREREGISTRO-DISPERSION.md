# Preregistro: ¿la dispersión entre árboles (S9 de MiMo) ordena imágenes que nunca usamos? (16 dic ~23:45, ANTES de ejecutar)

**Señal:** riesgo = desviación típica entre los 120 árboles de la fracción que cada uno predice (`candidatos/mimo2_s9_sem.py`).
Sin máscaras. **Ya visto (no es ciego):** en el banco interno, P5 p = 0,009 (semilla 12345), 0,568 (1), 0,035 (2), 0,037 (3): 3 de 4 semillas bajo 0,05, aceptadas 9,1-9,8 frente a 13,9-14,1 (la 1: 13,5).
Probada ~45 ideas el mismo día: una p de 0,009 entre tantas puede ser suerte.

**Prueba (idéntica a `PREREGISTRO-CONFIRMACION.md`):** 24 imágenes Helios NanoLab, BSE dwell bajo, 5 y 20 kV (8 por muestra), que no
sirvieron para elegir la señal. Se entrena con las 4 regiones de UNA muestra (10 kV) y se evalúan las 16 imágenes de las otras dos; tres
entrenamientos. Semillas 12345, 1, 2 y 3: riesgo y error de cada imagen se PROMEDIAN; una sola prueba.
**Estadístico:** error medio de las 8 (50 %) de menor riesgo; referencia: permutar el riesgo dentro de cada muestra y kV.
**Se confirma** solo si p <= 0,05 (una cola), ganancia >= 1 pp y ganancia positiva en los 3 entrenamientos.
Si no, se cierra como las demás. Se informa también el proxy "fracción predicha". No se cambia nada después de ver los números.
El método entregado sigue siendo B pase lo que pase; no se evalúa la prueba externa.

## Resultado (16 dic ~23:30): NO SE CONFIRMA
Imágenes nuevas (24, 5 y 20 kV): error medio 14,75 pp; dispersión entre árboles: aceptadas 13,42 pp, ganancia **-0,02 pp**, **p = 0,525**;
por entrenamiento -0,17, +0,12, +0,00. Proxy (fracción predicha): ganancia -0,12, p = 0,541. Cerrada: no es una señal de duda.
La señal pasó el banco interno en 3 de 4 semillas (12 regiones), pero no mejora nada en imágenes que no sirvieron para elegirla.
