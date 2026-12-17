# Cómo funciona el programa (para explicarlo al equipo)

## La idea en una frase
Le enseñamos a la computadora, píxel por píxel, cómo se ve un carburo; después mira una foto nueva, marca los píxeles
que le parecen carburo y cuenta qué porcentaje son.

## Los pasos (`candidatos/claude_code_r2.py`)
| Paso | Función | Qué hace |
|---|---|---|
| 1. Emparejar brillo | `normalize` (del starter) | Estira los grises de cada foto para que todas vayan de oscuro a claro |
| 2. Describir cada píxel | `_rasgos` | 14 números por píxel (ver abajo) |
| 3. Quedarse con la posición | `_rango01` | Cambia cada número por su puesto dentro de su foto (*rank normalization*) |
| 4. Aprender | `Metodo.fit` | Toma 8000 píxeles por foto de entrenamiento, con su respuesta, y entrena el *random forest* |
| 5. Medir | `Metodo.decidir` | Pregunta al bosque por 100 000 píxeles; fracción = los que pasan de 0,5 |
| 6. Riesgo | dentro de `decidir` | Promedio de 4·p·(1−p): alto si el bosque duda |

**Los 14 números:** el gris; el gris suavizado a 4 tamaños; la fuerza de los bordes a 2 tamaños; 3 medidas de curvatura;
el detalle fino; cuánto varía el vecindario (2 tamaños); y la diferencia entre el más claro y el más oscuro de un cuadrito.

**Random forest:** 120 árboles de preguntas de sí/no ("¿este píxel es de los más oscuros de su foto?"). Cada árbol vota.

## El banco de pruebas (`harness.py`), para no hacer trampa
- `VistaEntrenamiento`: el método solo puede ver las respuestas de las muestras de entrenamiento.
- `correr_candidato`: a la foto de prueba le borra el nombre y le anota el coste de cada imagen que pide.
- `controles`: calcula las referencias (media, siempre barata, siempre cara, azar).
- `evaluar`: modo **interno** (entrena 1 muestra, prueba 2; para experimentar) y **externo** (entrena 2, prueba 1; una vez).

## Otras piezas
- `senal.py`: ¿la predicción se mueve con la foto?, ¿el riesgo sirve para abstenerse? (P2 frente a azar; P5 dentro de cada muestra)
- `datos_extra.py`: permite usar el dataset completo, solo de las muestras de entrenamiento.
- `caja.sh`: encierra el código de las otras IAs (sin internet, memoria limitada).
- `reproducir.py`, `figura_prediccion.py`: tablas y figuras.
- `patrones.py`, `fisica.py`, `fisica_graficas.py`: exploración con gráficas (miran las respuestas; no son resultados).

## Qué se fue añadiendo, en orden
1. **Starter del reto:** un umbral de gris (Otsu). Sirve de referencia.
2. **Ronda de candidatos:** umbrales, bosque por píxel (MiMo), regresión por histograma, agrupamiento sin etiquetas.
   Ganó el bosque por píxel: es la base del método.
3. **Interruptores para medir cada mejora:** datos extra, mezcla con la media, semilla, vista cara. Los datos extra y la
   mezcla no ayudaron; la entrega va sin ellos (`EXTRA=0`; `reproducir.py` lo fija).
4. **Reglas para pedir otra vista o abstenerse:** ninguna superó al azar. Se acepta siempre.
5. **Pruebas de la debilidad:** quitar el rango, añadir rasgos sin rango, unirlos. No se adoptaron.
6. **Confirmación con 24 imágenes nuevas** y **árbol de experimentos**: sin señal de duda validada.

## Lo que el programa no hace
No sabe cuándo está equivocado, y su número depende mucho de con qué muestras se entrenó.
