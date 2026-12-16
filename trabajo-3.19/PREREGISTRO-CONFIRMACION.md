# Preregistro C1: ¿la duda de U1 ordena imágenes que nunca usamos? (16 dic, ANTES de ejecutar)

Diseño revisado con Fable y MiMo (notas/consultas/CONFIRMACION-*.md).

**Imágenes nuevas:** Helios NanoLab, BSE, dwell bajo, **5 y 20 kV** (las del reto son de 10 kV): 24, 8 por muestra.
**Entrenamiento:** las 4 regiones de UNA muestra (10 kV); se evalúa en las 16 imágenes de las otras dos. Tres entrenamientos.
**Semillas 12345, 1, 2, 3:** el riesgo y el error de cada imagen se PROMEDIAN; hay una sola prueba (no cuentan como réplicas).
**Estadístico:** error medio de las 8 (50 %) de menor riesgo. Referencia: permutar el riesgo dentro de cada muestra y kV.
Ganancia = referencia - observado, promediada en los 3 entrenamientos.

**Se confirma la señal** solo si: p <= 0,05 (una cola), ganancia >= 1 pp y ganancia positiva en los 3 entrenamientos.
**Es mérito de U1** solo si además su ganancia supera a la del método base en >= 1 pp.
**Se informa también:** la misma prueba usando como riesgo la fracción predicha (proxy trivial) y el riesgo medio por kV.

No se cambia nada después de ver los resultados. Límites: son las mismas 3 muestras (quizá los mismos campos a otro voltaje);
no prueba nada sobre muestras, materiales ni equipos nuevos.

## Resultado (16 dic ~16:33). `python trabajo-3.19/confirmacion.py` (`--informe` relee las filas)
U1, imágenes nuevas: error 14,11 pp · al 50 % por duda 11,51 · ganancia **+0,90** · **p=0,224** · por entrenamiento -0,42 +0,79 +2,33.
Base: error 14,74 · al 50 % 13,70 · ganancia +0,37 · p=0,366. Proxy (fracción predicha): sin señal.
**No se confirma** (p > 0,05, ganancia < 1 y un entrenamiento negativo). La señal vista en la unión no aguanta imágenes nuevas.
Descriptivo, no era la prueba: U1 se equivoca algo menos que la base en 5 y 20 kV (14,11 frente a 14,74).
