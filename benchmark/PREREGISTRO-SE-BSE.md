# Preregistro (2026-12-16, escrito ANTES de ejecutar nada de esto)

## A. Diagnóstico IoU de B (medición, no elige modelo)
- B = bosque de `claude_code_r2.py` sin datos extra (EXTRA=0), semilla 12345, frontera 0,5.
- Regímenes: INTRA (mismo espécimen, deja una región entera fuera) y CRUZADO (entrena 1 espécimen, evalúa los otros 2; igual que el banco interno).
- Métricas por región: IoU, fracción predicha-real (con signo), error en frontera (<=3 px) y en cuerpo.
- Lectura: intra alto y cruzado bajo -> transferencia/prior; ambos bajos -> la imagen BSE no basta.
- Referencia trivial: "todo carburo" tiene IoU = fracción real.

## B. Experimento SE+BSE (un solo cambio sobre B)
- Cambio: el mismo bosque con los rasgos de `bse_low` y `se_low` concatenados. Cuesta las dos vistas.
- UNA ejecución del banco interno, semilla 12345.
- Éxito: MAE(todas) <= 13,5 pp (B bse_low = 14,00 ± 0,07 entre semillas).
- Si > 13,5: refutado, no se prueban variantes para rescatarlo.
- Secundarias (descriptivas): sesgo con signo por espécimen; comparación con B bse_high (13,20) al coste de cada uno.
- Límite: con 24 filas y 3 especímenes, diferencias de 0,5 pp pueden ser ruido.

## Resultados A y B (2026-12-16)
- IoU B bse_low: intra 0,686 (|err| 7,2 pp) vs cruzado 0,586 (14,0 pp). bse_high: 0,731 (5,5) vs 0,617 (13,2) -> el problema principal es la TRANSFERENCIA/prior.
- SE+BSE: 14,81 pp > 13,5 -> REFUTADO. No se prueban variantes.

## C. E2: corrección de prevalencia sin etiquetas (Saerens EM) — escrito ANTES de ejecutarlo
- Sobre B bse_low (EXTRA=0, semilla 12345). Probabilidades OOB del bosque calibradas con regresión isotónica (clases re-ponderadas a 50/50).
- En cada imagen de prueba: EM desde pi=0,5 (tol 1e-6, máx 500); fracción = pi. Sin hiperparámetros ajustables. UNA ejecución.
- Refutación: MAE(todas) > 13,5, o el promedio de |sesgo por espécimen| no baja >= 30 % (de 11,66 a <= 8,16).
