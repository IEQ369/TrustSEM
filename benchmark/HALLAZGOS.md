# Hallazgos del reto 3.19, ordenados por lo que pide el reto (16 dic ~15:00)
pp = puntos porcentuales de error en la fracción de carburo. "Interno" = entrena con 1 muestra y prueba en otra.

| El reto pide | Qué tenemos | Estado |
|---|---|---|
| Medir la fracción de área | Random forest por píxel. Externo 11,82 (constante 14,26); interno 13,96 | Hecho, débil |
| Confianza o fiabilidad | Ambigüedad del bosque: distingue muestras, no imágenes | Parcial |
| Aceptar / pedir vista / abstenerse | Pedir: ninguna regla supera al azar. Abstenerse al 50 % (vista cara): 13,2 -> 8,2 interno, por elegir la muestra fácil | Parcial |
| Error, coste, cobertura y 5 controles | Tabla y gráfico (`reproducir.py`) a cobertura 100 % | Falta la curva por cobertura |
| IoU | 0,69 dentro de muestra, 0,59 entre muestras | Hecho |
| Por muestra y paradas erróneas | Tabla por región; 3 de 12 dentro de 5 pp | Hecho |
| Ejemplos de vista útil y error confiado | En `submission/SUMMARY_EN.md` | Hecho |
| Explicar qué demuestra y qué no | Resumen en borrador | Falta la física de los carburos |

## El problema principal
B predice casi un número fijo dentro de cada muestra de prueba (desv. predicción / desv. verdad = 0,20), y el nivel depende
de la muestra de entrenamiento (ej.: entrenado con 9h responde 26-27 % a AsCast, cuya verdad es 33-62 %).
- **N1** (sin normalización por rango): se mueve (1,14) pero en mala dirección; 19,06. Ver `PREREGISTRO-NORMALIZACION.md`.
- Medido: la normalización por rango aplana la respuesta. Inferido: el brillo que entra al quitarla no indica cantidad.
- Sin probar: ajuste afín centrado en la moda (idea de Fable), CDF congelada del entrenamiento (idea de MiMo), limpieza de ruido.

## Ruido (consulta a DeepSeek, opinión)
No lo ve como problema principal. Propone bilateral o non-local means; riesgo de borrar carburos pequeños. Sin probar.

## Para declarar en la entrega
- 70 ejecuciones registradas del banco (67 internas, 3 externas), al 16 dic ~18:00.
- El método base (`claude_code_r2.py`) tuvo 10 ejecuciones internas; el máximo que nos fijamos era 5 (datos extra, vista y semillas).
- El externo no es independiente: el desarrollo ya había usado las 3 muestras. n = 3.

## Consejo sobre el promptazo (opinión, 16 dic ~15:10) y comprobación
- Veredicto en `archive/ai-council/promptazo/VEREDICTO.md`. Pide: P5 exploratorio y no filtro; predeclarar la ejecución que cuenta y la
  vista; reportar efecto y tabla por región; corregir la línea sobre la ambigüedad del bosque.
- Comprobado: con una duda perfecta (riesgo = error real, inalcanzable) P5 da p < 0,001, así que la prueba se puede pasar.
- El presidente recibió el texto cortado (prompt de 58 KB); las revisiones casi no le llegaron. Los 5 asesores sí lo leyeron entero.
- El consejo no conocía el hallazgo de la predicción casi fija.

## Ronda 3, señal de DeepSeek (estabilidad al perturbar) con semillas (16 dic ~15:30)
Original P2 p=0,009; semillas 1-3: p=0,014 / **0,573** / 0,017 (aceptadas 9,80 / **14,42** / 9,76 pp). No es estable: **no se adopta**.

## Ronda 3 completa (16 dic ~15:50), verificada en interno
**Medir** (base 13,96): gpt afín en la moda 28,95 · mimo rango congelado 18,86 · deepseek mediana 13,71 ·
fable 8 rasgos globales del histograma 13,99 / 13,55 / 13,34 / 13,67 (dispersión ~0,40; correlación ~0,60) ·
nvidia rasgos locales sin rango 13,19 / 12,93 / 13,06 / 12,54 (dispersión ~0,39; correlación 0,55).
Lectura: añadir información sin rango JUNTO a la de rango hace que la predicción siga mejor a la imagen (dos IAs, 4
semillas cada una). Pero AsCast empeora (16 -> 20 pp), así que no cumple el criterio de mejora útil. No se adopta todavía.
**Dudar:** gpt desacuerdo de vistas, mimo bordes y fable longitud de correlación: refutadas. nvidia forma: P2 p=0,15.
deepseek perturbar: no aguanta semillas. Gemini no corrió (cuota); sonnet se detuvo por un comando no permitido.
**Dato físico (fable, comprobado en la tabla):** Nital se tomó a 0,3 µs y Vilella a 0,5 µs: ataque y dwell van juntos.
Aceptar solo por ese dato (quitar Nital) da 11,73 pp, mejor que cualquier señal de imagen probada con la vista barata.

## Confirmación y árbol (16 dic ~16:35)
- La duda de la unión NO se confirma en 24 imágenes nuevas (ganancia +0,90, p=0,22). No entra como señal.
- Árbol (DeepSeek, rama B): desacuerdo entre modelos no ordena el error (p=0,31). Su frase sobre "polaridad invertida en
  AsCast" es FALSA (carburo más oscuro que la matriz en las 12 regiones) y no debe usarse. MiMo: rechazado por su filtro.
- Conclusión para la entrega: **no tenemos una señal validada para saber cuándo parar**; lo que sí hay es el diagnóstico de
  por qué (la predicción casi no varía dentro de una muestra) y las pruebas que lo sostienen.

## Entrega y ronda 4 (16 dic ~18:00)
- Resumen reescrito (`submission/SUMMARY_EN.md`, menos de 2 páginas; `RESUMEN_ES.md`) y figura predicho/real (`figura_prediccion.py`).
- En la prueba externa la dispersión es 0,51 (correlación +0,29); el 0,20 es de las pruebas internas. No mezclarlos.
- Ronda 4 (árbol) PARCIAL: DeepSeek solo rama B (2 nodos); MiMo (rama A) bloqueado, 0 nodos; rama C sin lanzar.
- Falta para la entrega: curva error-coste-COBERTURA (la actual es solo a cobertura 100 %).

## Patrones con trozos de 256 px (16 dic ~18:30, EXPLORATORIO, usa máscaras; `patrones.py`)
- 192 trozos (no independientes). En 10 de 12 imágenes, los píxeles oscuros (Otsu) siguen al carburo real con r 0,81-1,00
  y pendiente ~1; lo que cambia es el DESFASE por imagen (de +0 a -19 pp). Error por trozo 14,4 pp; 9,1 si se conociera el desfase.
- AsCast_Detail_Nital (r 0,21; +51 pp): el ataque deja surcos negros en los bordes; Otsu separa los surcos y junta carburo con matriz.
  El carburo sigue siendo más oscuro que la matriz (160 frente a 198).
- Q980_0h_WC_Overview_Nital (r 0,17; -25 pp): la matriz tiene zonas moteadas tan oscuras como el carburo; el carburo es liso.
- Sin probar: quitar los surcos finos antes del umbral; usar lisura además del gris.
- Árbol completo: ver ARBOL.md. Total 79 ejecuciones registradas (76 internas, 3 externas).
- Fable y MiMo sobre el patrón: exploratorio; no contarlo como hallazgo (n real 12 imágenes; el 9,1 es un oráculo).
  Fable: una sola prueba preregistrada de surcos+lisura. MiMo: no tocar el método; como mucho apéndice.

## Revisión física de las 774 imágenes (16 dic ~19:00, EXPLORATORIO; `fisica.py`, `fisica_graficas.py`; Otsu, NO el bosque)
- OJO: las 774 imágenes son solo 12 CAMPOS (muestra x ataque x Detail/Overview), cada uno fotografiado ~64 veces. n efectivo = 12.
- Error al contar oscuros: BSE 10,7 · SE 28,4 · InLens 32,1 pp.
- Voltaje en BSE: 5 kV 18,9 · 10 kV 12,4 · 20 kV 5,0. Pareado (mismo campo y condición): 20 kV gana a 5 kV en 88 % de 86 pares;
  a 10 kV en 68 % de 92 (AsCast solo 50 %).
- AsCast con IoU<0,25 (26 imágenes): campos Detail; las 10 miradas tienen surcos negros alrededor del carburo (misma causa).
- Sin máscara, en BSE: "dos tonos" (eta de Otsu) va con menos error (rho -0,51; 5/6 grupos). Sin probar contra el bosque.
- Fable: el -0,82 fondo-oscuro/IoU es casi circular; no contarlo. Consultas en notas/consultas/FISICA-*.md.

## Cierre del 16 dic (noche)
- Las IAs en copias aisladas (Fable 5 ideas, MiMo 8+10, DeepSeek 9): ninguna pasó, salvo la dispersión entre árboles de MiMo (interno: 3 de 4 semillas con P5 < 0,05).
  Confirmación preregistrada en 24 imágenes nuevas: ganancia -0,02 pp, p = 0,53. NO se confirma. Más de 45 ideas en total.
- Prueba con todas las imágenes BSE del dataset (277 en total, 91–93 por muestra retenida, mismos 12 campos): el error del bosque no baja con el voltaje
  (5/10/20 kV: 12,1/11,5/12,7 pp); manda el sesgo por muestra (AsCast -12, Q980_0h +4, Q980_9h +15 pp). Contar píxeles oscuros sí mejora con el voltaje.

## Filtro por objetos (17 dic ~01:15, O1, interno): idea nacida de mirar las imágenes
Quitar de la máscara predicha lo fino (apertura r=3) y lo pequeño (<1000 px): MAE interno 13,96 -> 11,67 (4 semillas: -2,15 a -2,35); 3 -> 8 regiones dentro de 5 pp.
Sesgo de las templadas casi desaparece (9 h: +15,4 -> +7,4); AsCast empeora +2,0 a +2,3 (subpredice más). NO pasa la regla escrita antes (AsCast > +2 en la 12345).
No evaluado en la prueba final. Método entregado: B.
