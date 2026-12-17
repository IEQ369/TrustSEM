# Preregistro de las tres decisiones (16 dic ~19:45, escrito ANTES de calcular)

**Ya visto (no es una prueba ciega):** exploramos "dos tonos" sobre el dataset completo contra el error de contar píxeles
oscuros. Nunca contra el error del bosque.

**Señal:** eta = separación de Otsu (varianza entre las dos clases / varianza total) sobre la foto normalizada (1-99) y
suavizada (gauss 1). Riesgo = 1 - eta. No usa máscaras.

**Prueba 1 (la señal):** sobre las predicciones internas de B (BSE barata, semilla 12345), abstenerse en el 50 % de más riesgo.
**Pasa** si el error de las aceptadas baja >= 1 pp respecto a todas Y P5 (azar dentro de cada muestra) da p <= 0,05.

**Política (la que ejecuta el programa), fijada sin mirar errores:**
1. Pide BSE barata. Si eta >= T_baja -> ACEPTA.
2. Si no, PIDE OTRA VISTA (BSE de dwell alto). Si eta de esa foto >= T_alta -> ACEPTA la fracción de la vista cara.
3. Si no -> SE ABSTIENE.
T_baja y T_alta = mediana de eta de las 4 fotos de ENTRENAMIENTO en cada vista (no usan máscaras ni fotos de prueba).

**Pasa** si el error de las aceptadas es menor que el de una política al azar con las mismas cantidades de vistas extra y
abstenciones por muestra (p <= 0,05) y la cobertura es >= 50 %.

**Si no pasa:** el programa conserva las tres salidas, declaradas EXPERIMENTALES Y NO VALIDADAS, y el resultado principal
sigue siendo la medida de B aceptando todo. No se cambian umbrales ni señal después de ver los números.
**Solo banco interno.** La política no se evalúa sobre la prueba externa: sería mirarla por segunda vez.

## Resultado (16 dic ~20:00): NO PASA
Señal: al 50 % de cobertura 12,91 frente a 13,96, P5 p=0,213 (P2 p=0,309).
Política: cobertura 54 % (10 aceptan directo, 14 piden otra vista, 11 de ellas se abstienen), error aceptadas 14,34 frente a
13,96 aceptando todo y 13,77 al azar (p=0,671); 85 % de las aceptadas erran > 5 pp; coste 15,6x.
Corrección durante el análisis: la primera versión de `diagnostico_decide.py` asignaba mal la muestra de entrenamiento de
cada fila (daba 13,79, p=0,37). El programa en el banco era correcto; corregido, coinciden las 24 filas. Regla sin cambios.
