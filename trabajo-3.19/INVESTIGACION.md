# Investigación: lo que descubrimos (16 dic)

pp = puntos porcentuales de error en la cantidad de carburo. "En el programa" = forma parte del método que se entrega.

## Pruebas con el programa
| Idea | Qué pasó | ¿En el programa? |
|---|---|---|
| Random forest por píxel con rasgos por rango | 11,82 frente a 14,26 de adivinar la media | **Sí, es la base** |
| Quitar el rango | Se mueve más, se equivoca más (14,0 → 19,1) | No |
| Añadir rasgos sin rango junto a los de rango | Sigue mejor cada foto; empeora AsCast | No (queda como hallazgo) |
| Datos de otros microscopios, imagen SE, corregir proporción | Empeoraron | No |
| Reglas para pedir la imagen cara | No ganan al azar o solo reconocen la muestra | No |
| Señales de duda (acuerdo, estabilidad, forma, bordes, histograma, dwell) | Ninguna se sostuvo | No |
| Duda del modelo unido, en 24 imágenes nuevas | p = 0,22: no confirmada | No |

## Física de las imágenes (exploratorio: con máscaras y contando píxeles oscuros, todavía no con el programa)
- **12 zonas, no 774:** el dataset completo son los mismos 12 campos en muchas condiciones.
- **Detector:** BSE 10,7 · SE 28,4 · InLens 32,1 pp. BSE ve la composición; los otros, sobre todo la forma de la superficie.
- **Voltaje (BSE):** 5 kV 18,9 · 10 kV 12,4 · 20 kV 5,0 pp. En la misma zona, 20 kV gana a 5 kV en 88 % de los casos y a
  10 kV en 68 % (en AsCast, 50 %). La explicación (menos peso de la superficie atacada) es una suposición.
- **Dos fallos:** AsCast tiene surcos negros del ataque alrededor del carburo; las templadas, un fondo rugoso y oscuro
  donde el carburo se distingue por ser liso.
- **Desfase:** dentro de una foto, más oscuro = más carburo; lo que cambia de foto a foto es desde dónde contar.
- **Sin ver la respuesta:** las fotos con dos tonos bien separados se equivocan menos.

## Siguiente paso (sin probar)
"Dos tonos" como señal de duda del programa · 20 kV como otra vista · quitar surcos y usar lisura · estimar el desfase.

Cómo repetirlo: `patrones.py`, `fisica.py`, `fisica_graficas.py`. Figuras en `resultados/patrones/`.

## Prueba con MicroNet (16 dic)
Red preentrenada en microscopía + el mismo bosque: **19,66 frente a 13,96**. Dentro de una muestra funciona (IoU 0,64),
pero pasa peor de una muestra a otra. No entra al programa.
OJO (Fable y MiMo): se cambiaron dos cosas a la vez, los rasgos y la normalización por foto. La conclusión vale solo
para esa configuración; no demuestra que MicroNet o las redes no sirvan.
