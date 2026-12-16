# GUION — vídeo 2:00 — reto 3.19 "Know when to stop"
Idioma del vídeo: inglés sencillo. Traducción al español bajo cada línea (subtítulo).
Narradores: **P1** (abre y cierra · visión general) · **P2** (problema y señales de parada) · **P3** (cifras y límites).
Cada escena indica figura y quién narra. Duración total: 120 s. Sin música fuerte; sin gráficos animados que oculten cifras.

---

## Escena 1 — 0:00–0:12 (12 s) · P1 · Figura 1
**Figura 1:** recorte SEM real (bse_low, 1024×1024) de una región de entrenamiento; a la derecha, la máscara de carburos superpuesta en color. Título: "Know when to stop — carbide fraction from SEM crops".
- EN: This is high-chromium cast iron under an electron microscope. It contains hard regions called carbides. We must estimate the area fraction of carbides from one small image. And we must know when our answer is good enough.
- ES: Esta es una fundición de hierro con alto cromo bajo un microscopio electrónico. Contiene zonas duras llamadas carburos. Debemos estimar la fracción de área de carburos a partir de una imagen pequeña. Y debemos saber cuándo nuestra respuesta es suficientemente buena.

## Escena 2 — 0:12–0:28 (16 s) · P2 · Figura 2
**Figura 2:** esquema simple: recorte 1024×1024 → (fraction, risk, accept). Al lado: tabla de coste de vistas (bse_low = 1; bse_high ≈ 25×). 12 regiones · 3 especímenes.
- EN: The input is a 1024 by 1024 crop. The output is a fraction between 0 and 1, a risk value, and an accept decision. We can ask for a better view, but a high resolution view costs about 25 times more. So we must be careful when we stop.
- ES: La entrada es un recorte de 1024 por 1024 píxeles. La salida es una fracción entre 0 y 1, un valor de riesgo y una decisión de aceptar. Podemos pedir una vista mejor, pero una vista de alta resolución cuesta unas 25 veces más. Así que debemos ser cuidadosos al parar.

## Escena 3 — 0:28–0:48 (20 s) · P3 · Figura 3
**Figura 3:** barras de MAE (pp) de los controles: media de entrenamiento 15,36 · siempre baja 15,67 · siempre alta 14,41 · aleatorio 14,43. Inset: fracción real media por espécimen ≈ 45 % · 32 % · 22 %.
- EN: First, the hard truth. The three specimens have very different carbide fractions: about 45, 32 and 22 percent. So a simple guess is already strong. The training mean gives 15.36 points of error. Always guessing high gives 14.41. These baselines are hard to beat.
- ES: Primero, la verdad difícil. Los tres especímenes tienen fracciones de carburo muy distintas: unos 45, 32 y 22 por ciento. Así que una suposición simple ya es fuerte. La media de entrenamiento da 15,36 puntos de error. Apostar siempre por alto da 14,41. Estas líneas base son difíciles de batir.

## Escena 4 — 0:48–1:10 (22 s) · P1 · Figura 4
**Figura 4:** barras: bosque + rasgos multiescala normalizados por rango → 14,00 ± 0,07 con bse_low; 13,20 con bse_high. Referencia punteada de los controles de la Figura 3. Decir en voz alta: "mejora pequeña, error todavía grande".
- EN: Our best estimator is a pixel classifier. It is a random forest on multi-scale features. We normalize each feature by its range inside each image. With a standard view, the error is 14.00 points. With a high resolution view, 13.20 points. Better than the baselines, but the error is still large.
- ES: Nuestro mejor estimador es un clasificador de píxeles. Es un bosque aleatorio sobre rasgos multiescala. Normalizamos cada rasgo por su rango dentro de cada imagen. Con una vista estándar, el error es de 14,00 puntos. Con una vista de alta resolución, 13,20 puntos. Mejor que las líneas base, pero el error sigue siendo grande.

## Escena 5 — 1:10–1:32 (22 s) · P2 · Figura 5
**Figura 5:** tabla corta de puertas de parada probadas y refutadas, con su número: estabilidad de umbral (Spearman ≈ 0) · desacuerdo de umbrales (≈ 0) · modelo de riesgo ridge (≈ 0) · ambigüedad del bosque (≈ 0) · puerta R3: 13,44 pp a 16× el coste vs azar al mismo coste 13,51 ± 0,21.
- EN: Now the core question: when to stop? We tested risk signals: threshold stability, threshold disagreement, ridge risk models, and forest ambiguity. None of them work. Their correlation with the true error is near zero. One gate gave 13.44 points at 16 times the cost. Random spending gave 13.51. We do not have a reliable stop signal.
- ES: Ahora la pregunta central: ¿cuándo parar? Probamos señales de riesgo: estabilidad de umbral, desacuerdo de umbrales, modelos de riesgo ridge y ambigüedad del bosque. Ninguna funciona. Su correlación con el error real es casi cero. Una puerta dio 13,44 puntos con 16 veces el coste. Gastar al azar dio 13,51. No tenemos una señal de parada fiable.

## Escena 6 — 1:32–1:52 (20 s) · P3 · Figura 6
**Figura 6:** dos barras de IoU con su error asociado: intra-espécimen IoU 0,69 (error 7,2 pp) vs cruzado IoU 0,59 (error 14,0 pp). Nota al pie: "SE como estimador: 23–31 pp · mezclar más datos: 14,53–15,01 (refutado)".
- EN: We also found the main obstacle. Inside one specimen, our masks match well: IoU 0.69. Across specimens, IoU drops to 0.59 and the error almost doubles, from 7.2 to 14.0 points. The problem is transferring between specimens, not segmenting inside one specimen.
- ES: También encontramos el obstáculo principal. Dentro de un espécimen, nuestras máscaras coinciden bien: IoU 0,69. Entre especímenes, el IoU cae a 0,59 y el error casi se duplica, de 7,2 a 14,0 puntos. El problema es transferir entre especímenes, no segmentar dentro de un espécimen.

## Escena 7 — 1:52–2:00 (8 s) · P1 · Figura 7
**Figura 7:** diapositiva de estado con hueco explícito: criterio preregistrado (MAE interno ≤ 12,5 pp y mejora a B bse_low = 13,96 en al menos 2 de 3 especímenes) · casilla vacía "RESULTADO EXTERNO: [EXTERNO]".
- EN: External results are not run yet. Our preregistered rule is clear: at most 12.5 points of error, and better than 13.96 in two of three specimens. Until then, the question stays open: [EXTERNO].
- ES: Los resultados externos aún no se han ejecutado. Nuestra regla preregistrada es clara: como máximo 12,5 puntos de error y mejorar a 13,96 en dos de tres especímenes. Hasta entonces, la pregunta sigue abierta: [EXTERNO].

---

## Huecos [EXTERNO] (rellenar solo tras correr el banco externo)
1. Escena 7, Figura 7: MAE externo del candidato presente: [EXTERNO].
2. Escena 7, Figura 7: nº de especímenes mejorados vs B (13,96): [EXTERNO].
3. Escena 4 (opcional): si el externo confirma o desmiente 13,20 con bse_high: [EXTERNO].
4. Escena 5 (opcional): si alguna puerta de parada funcionó en externo: [EXTERNO].

## Estado epistémico de las cifras del guion
- **Verificado** (documentado en el repo, no re-ejecutado por mí): controles 15,36 / 15,67 / 14,41 / 14,43 y fracciones ≈45/32/22 % (`trabajo-3.19/CONTEXTO.md`); bosque multiescala 14,00 ± 0,07 y 13,20 (CONTEXTO, lección 3); puertas refutadas y R3 13,44 vs 13,51 ± 0,21 (CONTEXTO, lección 6); IoU 0,69 / 0,59 y errores 7,2 / 14,0 pp (CONTEXTO, actualización 2026-12-16); SE 23–31 pp, más datos 14,53–15,01, SE+BSE 14,81, EM 17,46 (CONTEXTO); B bse_low = 13,96 y criterio ≤ 12,5 pp (`PREREGISTRO-MIMO.md`); 12 regiones y 3 especímenes (CONTEXTO).
- **Inferido:** que el obstáculo principal es la transferencia entre especímenes (interpretación de la actualización del IoU); el reparto de tiempos y la selección de figuras (decisiones de guion).
- **Desconocido:** todo lo marcado [EXTERNO]; si 13,20 se sostiene fuera del entrenamiento; cualquier resultado final de aceptación.
- Ejecuciones del banco en esta tarea: **0**. Fuentes leídas: `CONTEXTO.md`, `PREREGISTRO-MIMO.md`, `resultados/comparacion_interna.md`, `resultados/intentos.log`.
