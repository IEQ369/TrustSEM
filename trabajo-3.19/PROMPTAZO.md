# PROMPTAZO ronda 3: medir mejor cada imagen y saber cuál está mal medida

## Reto
Imágenes SEM de fundición de alto cromo. Medir la fracción de área de carburos eutécticos, dar una confianza y decidir:
aceptar, pedir otra vista (BSE de alto dwell, 25x más cara; o SE) o abstenerse. Hay que reconocer los casos difíciles,
no descartar casi todo. El jurado valora comprensión del problema, significado físico y robustez (rúbrica no publicada).

## Datos y método actual (solo mediciones)
3 muestras, 4 regiones cada una (2 aumentos x 2 ataques químicos), recortes de 1024 px, máscaras aproximadas.
Vistas por región: bse_low, bse_high, se_low, se_high. En bse_low los carburos son de media más oscuros que la matriz,
pero el nivel de gris cambia mucho de una imagen a otra (no hay un umbral común). Modelo: random forest por píxel sobre 14 rasgos multiescala
normalizados por rango dentro de la imagen; fracción = píxeles con p > 0,5. Validación interna: entrenar con 1 muestra,
probar en otra (6 grupos de 4 regiones).
- Error medio: bse_low 13,96 pp; bse_high 13,20 pp.
- IoU: dentro de la muestra 0,69; entre muestras 0,59.
- Con el mejor corte por imagen usando la máscara (inalcanzable): 6,0 pp.
- Riesgo = media de 4p(1-p). Spearman riesgo-error dentro de cada grupo (bse_high): 0,0 0,0 0,0 0,4 1,0 0,8.
- Abstenerse al 50 % por ese riesgo (bse_high): 8,16 pp vs 13,20 al azar; permutando el riesgo dentro de cada muestra: 9,20 (p=0,25).
- Con bse_low: 12,37 vs 13,96 al azar (p=0,23).

## Ya probado para medir mejor o pedir otra vista (validación interna, error en pp; no lo repitas tal cual)
Controles: media de entrenamiento 15,36 · siempre vista baja (Otsu) 15,67 · siempre alta 14,41. Base actual: 13,96.
- Umbrales (Otsu y ajustado): no superan a la media. Con vistas SE: 23-31.
- Regresión desde el histograma: 15,29 en su mejor variante.
- Base + más imágenes de otros microscopios y voltajes: 15,01; solo del mismo microscopio: 14,53.
- Base + SE y BSE como rasgos: 14,81. Base + corrección de proporción (EM): 17,46. Base mezclada 50/50 con la media: 14,66.
- Base con corte de probabilidad fijo aprendido: 22,14.
- Dato clave: la base predice casi un número fijo dentro de cada muestra de prueba (desv. predicción / desv. verdad = 0,2);
  el nivel depende de con qué muestra se entrenó. Quitar la normalización por rango: la dispersión sube a 1,14 pero
  el error empeora a 19,06 y la correlación dentro de la muestra cae de +0,25 a -0,08.
- Agrupar píxeles sin etiquetas (GMM por imagen, el bosque solo elige el grupo): 12,01 (semillas 12,02-12,22);
  por muestra 19,4 / 10,4 / 6,2 y casi no sigue las regiones dentro de cada muestra.
- Pedir la vista cara según la ambigüedad del bosque: 13,44 con 16x el coste; al azar con el mismo coste: 13,51 +- 0,21.
- Pedir la vista cara según la estabilidad del umbral: no superó al azar.

- Ronda 3: afín en la moda 28,95; rango calculado en entrenamiento 18,86; mediana 3x3 13,71.
- Ronda 3, PROMETEDORAS (4 semillas): rango + 8 rasgos globales del histograma 13,34-13,99; rango + rasgos locales sin
  rango 12,54-13,19. Ambas: dispersión ~0,40 y correlación por región ~+0,6 (base 0,20 y +0,25), pero AsCast empeora de 16 a ~20.
- Ojo: Nital se tomó a 0,3 µs y Vilella a 0,5 µs (ataque y dwell van juntos). Aceptar solo Vilella: 11,73 al 50 %.

## Ya probado como señal de duda, sin éxito
Estabilidad del umbral, desacuerdo entre umbrales, ruido, contraste, regresión ridge del error, desacuerdo vista barata-cara,
bordes predichos frente a gradiente, longitud de correlación, forma y tamaño de manchas, perturbar la imagen (no aguanta semillas).
Ambigüedad del bosque: P2 pasa con la vista cara en 3 semillas; P5 no. Distingue la muestra fácil, no regiones.

## Restricciones
Menos de 1 día. CPU, numpy/scipy/scikit-learn. Sin usar máscaras de la muestra de prueba. La prueba externa ya se vio
y no sirve para decidir. Pocas señales: cuantas más se prueban con 12 regiones, más fácil es acertar por azar.

## Dos misiones
1. **Medir:** una forma de que la predicción cambie con la CANTIDAD de carburo de cada imagen (no con su brillo).
2. **Dudar:** una señal, calculable sin máscara, que avise de qué imagen concreta está mal medida.
Con estos datos puede que no se pueda; decirlo con pruebas es un resultado válido. Termina con una frase sobre el
significado físico de lo que encontraste, que sirva para el resumen. El tamaño del píxel no está calibrado: usa píxeles.
