# Preregistro: ¿la normalización por rango hace que B casi no mire la imagen? (16 dic ~14:45, ANTES de ejecutar)

**Un solo cambio (N1):** quitar `_rango01` de los 14 rasgos. Se mantiene `normalize` (percentiles 1-99 por imagen),
bosque, muestreo, semilla 12345, umbral 0,5, vista `bse_low`, sin datos extra. Solo banco interno, una ejecución.

**Base B (ya medida):** MAE 13,96 · dispersión = media en los 6 grupos de desv(predicción)/desv(verdad) ≈ 0,2 ·
correlación media dentro de grupo ≈ 0,26.

**Criterios**
- La sospecha se **apoya** si la dispersión llega a >= 0,5 sin que baje la correlación media.
- Se **refuta** si la dispersión queda < 0,3 (sigue respondiendo casi lo mismo).
- Entre 0,3 y 0,5: no concluyente.
- **Mejora útil** (aparte): MAE <= 12,96 sin empeorar ninguna muestra en más de 2 pp.

Límites: el primer intento de MiMo sin rango (17,8) cambiaba además el estimador, así que no sirve de precedente.
El externo ya se vio: esto es exploratorio y el método entregado sigue siendo B salvo decisión explícita.

## Resultado (16 dic ~14:50)
N1: MAE **19,06** (B: 13,96) · dispersión **1,14** (B: 0,20) · correlación media **-0,08** (B: +0,25).
Por muestra: AsCast 23,06 · Q980_0h 26,48 · Q980_9h 7,64.
Según los criterios: **no concluyente** (la dispersión sube pero la correlación baja). **No hay mejora útil.**
Medido: el rango es lo que aplana las predicciones. Sin él se mueven, pero a menudo en sentido contrario a la verdad
(AsCast: correlación -0,73 y -0,52). Inferido: el brillo que deja pasar no equivale a cantidad de carburo.
Reproducir: `python trabajo-3.19/diagnostico_norm.py claude_code_r2_R2-1 claude_code_n1`
