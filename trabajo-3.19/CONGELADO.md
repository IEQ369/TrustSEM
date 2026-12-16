# Conjunto congelado para la evaluación EXTERNA (propuesto 2026-12-16; NO ejecutado: falta el visto bueno del coordinador)
- Métodos, en una sola pasada: constante (media de entrenamiento, la imprime el banco), B bse_low (PRIMARIO), B bse_high (secundario, 25x).
- Se publican los tres resultados, salgan como salgan. Repetir solo si hay un fallo de ejecución, y anotándolo.
- Política: sin puerta (ninguna superó al azar). accept=True fijo y riesgo reportado; se informa la tasa de paradas erróneas (tolerancia 5 pp).
  Dicho explícitamente: el riesgo no ordena regiones; con ~14 pp de error, una regla estricta por tolerancia se abstendría siempre.
- DECLARAR: el externo NO es virgen. El banco interno rotó los 3 especímenes, así que sus etiquetas ya influyeron en la elección de B
  y en las lecciones. Es una confirmación no independiente. n efectivo = 3, sin pruebas de significancia.
- Comandos:
  EXTRA=0 .venvs/sem319/bin/python trabajo-3.19/harness.py trabajo-3.19/candidatos/claude_code_r2.py --salida trabajo-3.19/resultados/externo_B_baja
  EXTRA=0 VISTA=bse_high .venvs/sem319/bin/python trabajo-3.19/harness.py trabajo-3.19/candidatos/claude_code_r2.py --salida trabajo-3.19/resultados/externo_B_alta
- Huellas sha256 en el momento de congelar:
  7723b0c20ffb2e1ad17df6774656d364c2187d599983026c0790184c35bb60ee  trabajo-3.19/candidatos/claude_code_r2.py
  c6e3cc6db1e13737c5baae6647ccbd5be7ae8a75ee668768b5001ca59c962053  trabajo-3.19/harness.py

## Añadido 2026-12-16 (antes de correr el externo): secundario de MiMo
- `candidatos/mimo_nosup_v2.py` (GMM por imagen; el bosque de B solo elige el grupo), semilla 12345, coste 1x.
- Entra por el criterio de PREREGISTRO-MIMO.md, JUSTO: interno 12,01 (semillas 1-4: 12,02 a 12,22). Gana a B en Q980_9h (6,2 vs 15,4)
  y en Q980_0h solo por 0,11 con la semilla 12345 (con las otras 4 semillas pierde). En AsCast es peor (19,4 vs 16,0).
- Advertencias: correlación dentro de AsCast y 9h negativa (-0,4): parece cambio de nivel, no mejor lectura de la región; y se eligió entre varias variantes.
- B bse_low sigue siendo el PRIMARIO.
- Comando: .venvs/sem319/bin/python trabajo-3.19/harness.py trabajo-3.19/candidatos/mimo_nosup_v2.py --salida trabajo-3.19/resultados/externo_mimo_nosup
- sha256: 10562c6db23762d2fcc9e4bbe4b95ea0a5084d7ed241ae69f201d4a6dd191bb1

## Preregistro del promedio por espécimen (escrito ANTES de correr el externo; el coordinador dio el OK)
- Regla: para cada espécimen retenido, la fracción de sus 4 regiones se sustituye por la media de las 4 predicciones (sin etiquetas).
  Supone saber que las 4 imágenes son de la misma muestra. Se calcula desde filas.csv del externo, sin correr nada más.
- Se aplica al candidato MiMo y, como control, a B bse_low.
- Origen: observación POST-HOC en el interno (MiMo 12,01 -> 7,18; B 13,96 -> 14,02).
- Se sostiene solo si MiMo-promedio es < 14,26 (constante externa), < MiMo por región y mejora >= 2 pp a B-promedio.
- Criterio de fallo de MiMo por región: MAE > 14,26 = no transfiere. n efectivo = 3.

## Ejecutado el 2026-12-16 ~00:55, una vez cada corrida. Resultados: RESULTADOS-EXTERNOS.md
