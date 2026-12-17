# Resultados externos (ejecutados UNA vez, 2026-12-16 ~00:55, según FROZEN-PLAN.md)
Entrena con 2 especímenes y prueba en el tercero. 12 regiones. Error en pp (menor es mejor).

| Método | AsCast | Q980_0h | Q980_9h | Media | Coste | Papel |
|---|---|---|---|---|---|---|
| Constante (media de entrenamiento) | 17,91 | 8,33 | 16,53 | 14,26 | — | control |
| **B, BSE barata** | 14,85 | 4,53 | 16,07 | **11,82** | 1× | **primario** |
| B, BSE cara | 17,04 | 3,74 | 12,61 | 11,13 | 25× | secundario |
| No supervisado (GMM) | 19,38 | 10,42 | 6,21 | 12,01 | 1× | secundario |
| No supervisado, promedio por espécimen | 8,55 | 8,33 | 4,65 | 7,18 | 1× | preregistrado, ver aviso |
| B barata, promedio por espécimen | 14,85 | 8,33 | 16,07 | 13,08 | 1× | control del promedio |

Controles del starter: siempre baja 15,67 · siempre alta 14,41. Paradas erróneas (tolerancia 5 pp): B 0,75; no supervisado 0,58.

## Cómo leerlo (obligatorio citar)
- **B (primario) mejora a la constante en los 3 especímenes** (11,82 vs 14,26). Aun así predice casi lo mismo en todas las regiones (desviación 2 a 5 puntos).
- **El externo no es independiente:** las etiquetas de los 3 especímenes ya influyeron en la elección de B.
- **El 7,18 NO es una confirmación nueva.** El método no supervisado casi no usa el entrenamiento (el bosque solo elige el grupo), así que
  sus predicciones externas dan las mismas cifras que las internas, donde se descubrió la idea. El preregistro no podía fallar y no aporta evidencia extra.
  Además supone saber que las 4 imágenes son de la misma muestra, y es una estimación del nivel de la muestra, no de cada región.
- n efectivo = 3: sin pruebas de significancia. Ninguna regla de decisión superó al azar.
