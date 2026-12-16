# Saber cuándo parar: qué puede y qué no puede decir una vista SEM barata

**Reto 3.19** · Copia en español de `SUMMARY_EN.md`, para entenderlo y revisarlo. Se entrega la versión en inglés.

## La pregunta
¿Cuánta área ocupan los carburos en una fundición de alto cromo, y vale la pena pagar una segunda imagen unas 25
veces más cara? Hay 12 regiones de 3 muestras (4 por muestra). El error se mide en puntos porcentuales (pp):
si la verdad es 40 % y predices 30 %, el error es 10 pp. El coste es un estimado (tiempo por píxel × píxeles).

## El método
Un *random forest* (muchos árboles de decisión) decide píxel por píxel si es carburo, mirando 14 medidas del
píxel y su entorno. Cada medida se convierte en su posición dentro de la propia imagen (*rank normalization*),
para que importen menos las diferencias de brillo entre muestras. La fracción es el porcentaje de píxeles
marcados. **Decisión: quedarse con la imagen barata**, porque ninguna regla para pedir otra le ganó al azar.

## Cómo se evaluó
Se entrena con dos muestras y se prueba en la tercera. Todo se fijó por escrito antes y la prueba final se corrió
una vez. **Aviso:** no es independiente, porque durante el desarrollo ya habíamos usado las tres muestras.

## Resultados (error en pp, menor es mejor)
| Método | Error | Coste |
|---|---|---|
| Adivinar la media del entrenamiento | 14,26 | 1× |
| **Nuestro método, imagen barata** | **11,82** | 1× |
| Nuestro método, imagen cara | 11,13 | 25× |
| Agrupamiento sin etiquetas | 12,01 | 1× |

## Lo que sí muestra
Con la imagen barata le ganamos a la media en las 3 muestras (en una, por muy poco). La imagen cara cuesta 25×
y solo mejora 0,7 pp.

## Lo que NO muestra
El método casi no sigue la verdad región por región (Pearson −0,31): predice valores parecidos aunque la verdad
cambie mucho. Solo acierta a menos de 5 pp en 3 de 12 regiones. El problema principal es pasar de una muestra a otra.

## Palabras que te pueden preguntar
- **Baseline:** método simple de referencia contra el que comparas.
- **Leave-one-specimen-out:** probar en una muestra que el modelo no vio al entrenar.
- **IoU:** cuánto se solapa la zona predicha con la real (1 = perfecto).
- **Spearman / Pearson:** si dos cosas suben y bajan juntas (de −1 a 1).
- **Abstenerse:** no dar respuesta cuando no hay confianza.

## ¿Puede abstenerse? (16 dic)
Con la imagen barata, no. Con la cara, rechazar la mitad más dudosa baja el error de 13,2 a 8,2 pp (pruebas
internas, 4 semillas), pero sobre todo porque se queda con la **muestra fácil**: no detecta qué imagen concreta está mal.
