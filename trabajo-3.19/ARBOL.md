# Árbol común: lo que ya se recorrió (banco interno, menor es mejor; controles: media 15,36 · siempre alta 14,41)
Lo mantiene el coordinador. Se puede volver a cualquier nodo, pero con un cambio DISTINTO.

```
raíz: medir la fracción de carburo y saber cuándo no fiarse
├── A. medir mejor
│   ├── A1 umbrales (Otsu y ajustado) .................. cerrada: no supera a la media
│   ├── A2 random forest por píxel, rasgos por rango ... VIVA: 13,96 (mejor base; IoU dentro 0,69, entre muestras 0,59)
│   │   ├── A2.1 más datos de otros microscopios ....... 15,01 y 14,53: empeora
│   │   ├── A2.2 SE + BSE como rasgos .................. 14,81
│   │   ├── A2.3 corregir la proporción (EM) ........... 17,46
│   │   ├── A2.4 mezclar con la media .................. 14,66
│   │   ├── A2.5 vista cara ............................ 13,20 (25x)
│   │   ├── A2.6 corte de probabilidad fijo aprendido .. 22,14 (el mejor corte depende de la muestra; techo 6,0)
│   │   ├── A2.7 sin normalización por rango ........... 19,06: las predicciones se mueven (dispersión 1,14) pero mal
│   │   ├── A2.8 afín centrado en la moda, sin rango ... 28,95
│   │   ├── A2.9 rango calculado en entrenamiento ...... 18,86
│   │   ├── A2.10 mediana 3x3 antes de los rasgos ...... 13,71 (correlación por región baja a +0,09)
│   │   ├── A2.11 rango + 8 rasgos globales del histograma ... VIVA: 13,34-13,99 (4 semillas); dispersión 0,40; corr +0,60; AsCast 20
│   │   └── A2.12 rango + rasgos locales sin rango ..... VIVA: 12,54-13,19 (4 semillas); dispersión 0,39; corr +0,55; AsCast 19-21
│   │   └── A2.13 A2.11 + A2.12 juntas ................ 12,74 (4 semillas); AsCast 19,8: no se adopta. Ver PREREGISTRO-UNION.md
│   ├── A3 agrupar píxeles sin etiquetas (GMM) ......... 12,01, frágil: casi no sigue las regiones dentro de cada muestra
│   └── A4 regresión desde el histograma ............... 15,29 en su mejor variante
├── B. saber cuándo dudar
│   ├── B1 estabilidad / desacuerdo de umbrales, ruido, contraste, ridge ... cerrada: no ordena el error
│   ├── B2 ambigüedad del bosque ....................... con vista cara P2 pasa, P5 no (p 0,25): reconoce la muestra
│   ├── B3 desacuerdo vista barata / cara .............. al 50 %: 13,88 (azar 13,19)
│   ├── B4 perturbar la imagen (ruido y 1 px) .......... P2 p 0,009 / 0,014 / 0,573 / 0,017: no estable
│   ├── B5 bordes predichos frente a gradiente ......... al 50 %: 18,06 (azar 13,96)
│   ├── B6 longitud de correlación de la imagen ........ al 50 %: 16,92
│   └── B7 forma y tamaño de manchas predichas ......... P2 p 0,15; P5 p 0,48
│   B8 desacuerdo entre base y modelo con rasgos sin rango ... P5 p 0,31: no
│   B9 ambigüedad de la unión A2.13 en imágenes nuevas (5 y 20 kV) ... ganancia 0,90, p 0,22: NO se confirma
└── C. cuándo pedir
    ├── C1 puerta por ambigüedad ....................... 13,44 frente a 13,51 al azar: no
    ├── C2 puerta por estabilidad ...................... no supera al azar
    └── C3 SE como señal de desacuerdo con umbrales .... no (SE sola: 23-31 pp)
```

Sin explorar (ejemplos, no obligatorios): juntar A2.11 y A2.12; qué le pasa a AsCast en ellas; separar el efecto del dwell (Nital 0,3 µs, Vilella 0,5 µs: ataque y dwell van juntos; aceptar solo Vilella da 11,73); señal de borde entre fases (ancho de la zona dudosa, islas pequeñas);
acuerdo entre vista barata y cara con el mismo modelo; estabilidad ante perturbar la imagen; forma de los carburos
predichos (tamaño, alargamiento) frente a la de entrenamiento; tratar Nital y Vilella por separado; error de falsos
positivos frente a falsos negativos en las muestras de entrenamiento.

## Árbol completo (ronda 4, 16 dic ~18:25): las 3 ramas cerradas por su regla, sin hallazgo
- A: mimo mezcla Otsu 50/50 13,27 (no llega) · gpt sin class_weight 15,42 · gpt media de probabilidades 15,53.
- B: deepseek desacuerdo p=0,31 · nvidia separación de histograma p=0,54 · nvidia dwell p=0,14.
- C: deepseek ruido 13,11 y valle 13,18 (solo reconocen la muestra) · sonnet recta de ruido 13,97 · clase de dwell 13,74.
- Sin probar (salió de `patrones.py`): quitar surcos negros antes del umbral; usar lisura además del gris.
