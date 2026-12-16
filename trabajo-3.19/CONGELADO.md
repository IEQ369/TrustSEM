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
