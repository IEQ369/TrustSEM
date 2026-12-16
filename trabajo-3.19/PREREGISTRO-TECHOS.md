# Diagnóstico de techos (2026-12-16, escrito ANTES de ejecutarlo). Medición con máscaras: NO es un método.
En cada región se elige el corte que maximiza el IoU usando su máscara ("corte perfecto") y se mide el error de fracción:
- I  : sobre la intensidad suavizada (sigma 2), cualquier polaridad -> ¿está la información en el brillo?
- Bx : sobre la probabilidad de B entrenado en OTRO espécimen -> ¿ordena bien los píxeles y solo falla dónde cortar?
- Bi : sobre la probabilidad de B entrenado en el mismo espécimen (sin esa región) -> techo del algoritmo.
Lectura: si Bx con corte perfecto <= 7 pp (frente a 14 con corte 0,5), el problema es DÓNDE CORTAR en cada imagen.
Si I <= 5 pp, el brillo basta y B sobra; si I es alto y Bx bajo, la textura aporta. Si todos son altos, falta información.

## Resultado (bse_low / bse_high), error de fracción en pp
I 4,12 / 3,41 · Bx@0.5 13,97 / 13,21 · Bx corte perfecto 5,95 / 5,19 · Bi corte perfecto 2,50 / 1,62.
Lectura según la regla: la información está en la imagen y B ordena bien los píxeles; el problema es DÓNDE CORTAR en cada imagen.
Son techos (usan la máscara), no resultados alcanzables.
