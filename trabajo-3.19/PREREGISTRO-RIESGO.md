# Preregistro: ¿sirve el riesgo de B para saber cuándo parar? (16 dic ~14:00, ANTES de calcular)

Datos: solo las filas del banco **interno** ya generadas (B `bse_low`, la corrida que da 13,96; y B `bse_high`, 13,20).
No se entrena nada ni se usa el externo para decidir. Riesgo = ambigüedad del bosque, tal como está.

Ya visto antes (no es a ciegas): en el interno, como puerta para comprar la vista cara, Spearman +0,30 y 13,24 vs 13,52
al azar (no se adoptó). En el externo, a posteriori, Spearman riesgo-error 0,64 sobre 12 regiones.

## Pruebas
Un "grupo" es (muestra de entrenamiento, muestra de prueba): 6 grupos de 4 regiones.
- **P1, por región:** Spearman(riesgo, error) dentro de cada grupo. Pasa si la media es >= 0,4 y es positiva en >= 4 de 6.
- **P2, abstenerse:** en cada muestra de entrenamiento (8 regiones de prueba), aceptar las de menor riesgo con cobertura 50 %
  (y 75 % como información). Comparar con aceptar al azar la misma cantidad (20000 sorteos). Pasa si el error de las
  aceptadas es >= 2 pp menor que el azar medio y p <= 0,10.
- **P3, por muestra:** en cada entrenamiento, ¿la muestra de prueba con más riesgo medio es la de más error medio?
- **P4, pedir otra vista:** Spearman(riesgo, error_baja - error_alta) dentro de cada grupo. Pasa como P1.

## Regla de decisión
- Se adopta "abstenerse por riesgo" solo si **P2 pasa**.
- Si P2 pasa pero P1 no: el riesgo distingue **muestras**, no regiones, y así se dirá.
- Si P2 falla: no se cambia la política; se anota y el siguiente paso es otra señal de riesgo.
- n efectivo = 3 muestras. Nada de esto se puede confirmar en datos nuevos: es exploratorio.

## Añadido tras P1-P4 (escrito antes de mirar estas dos cosas)
P2 pasó solo con `bse_high`. Se comprueba (a) qué muestras quedan aceptadas, y (b) UNA vez, descriptivo, sobre las filas
externas ya guardadas: la misma regla sin cambios (B `bse_high`, aceptar el 50 % y el 75 % de menor riesgo entre las 12).
(b) no confirma nada: el externo ya se había visto y no se ajusta nada con él.

## Resultados (16 dic ~14:15). Reproducir: `python trabajo-3.19/diagnostico_riesgo.py`
- `bse_low`: P1 media +0,03 (3/6); P2 50 % 12,37 vs azar 13,96 (p=0,23). **No pasa.**
- `bse_high`: P1 media +0,37 (3/6), no pasa; **P2 pasa**: 50 % 8,16 vs 13,20 (p=0,002), 75 % 10,18 (p=0,006); P3 3/3.
- P4 media +0,10: el riesgo barato no dice cuándo conviene pedir la cara.
- (a) En 2 de 3 entrenamientos acepta solo Q980_0h: distingue sobre todo **muestras** (la fácil), no regiones.
- (b) Externo, descriptivo: aceptar 6/12 -> 5,67 pp (constante en esas mismas regiones: 9,45); 9/12 -> 10,33; todas 11,13.
  Acepta 4 de Q980_0h y 2 de AsCast. Solo 3/6 dentro de 5 pp.
- Reservas: el p supone regiones independientes y no lo son (optimista); se probaron dos vistas; una sola semilla;
  cuesta la vista cara (25x); n efectivo = 3.

## Semillas (criterio escrito antes de ver los resultados)
B `bse_high` interno con SEED=1, 2 y 3. La señal **se mantiene** solo si P2 al 50 % pasa (>= 2 pp y p <= 0,10) en las tres.
Son repeticiones de robustez, no selección de candidato (se suman a las corridas ya declaradas de claude_code_r2).

## P5, propuesta por MiMo (escrita antes de correrla): ¿detecta mediciones malas o solo la muestra?
Igual que P2 al 50 %, pero la referencia al azar permuta el riesgo SOLO entre las 4 regiones de la misma muestra de prueba.
Pasa (hay señal dentro de la muestra) si p <= 0,10. Si no pasa: el efecto de P2 es identificar la muestra fácil.

**P5 resultado:** `bse_high` aceptadas 8,16 vs permutado dentro de la muestra 9,20 (p=0,25) -> **no pasa**. De la mejora de
13,2 a 8,2, unos 4 pp vienen de elegir la muestra fácil y 1 pp (no distinguible del azar) de elegir regiones.

**Semillas 1-3 (`bse_high`):** P2 al 50 % pasa en las tres (8,29 / 8,12 / 8,13 vs azar 13,45 / 13,12 / 13,18; p <= 0,002):
la señal **se mantiene**. P5 no pasa en ninguna (p = 0,16 / 0,25 / 0,27): sigue siendo identificación de la muestra fácil.
