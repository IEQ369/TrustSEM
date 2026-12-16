# Reto 3.19 "Know when to stop" — Resumen final (ES)

## 1. Problema
Estimar la fracción de área de carburos (0–1) de un recorte SEM 1024×1024 y devolver un riesgo y un `accept`.
Datos: 12 regiones (4 por espécimen) x 3 especímenes (`AsCast`, `Q980_0h_WC`, `Q980_9h_AC`); etiquetas
aproximadas (clasificador de píxeles WEKA + corrección experta). Las fracciones reales difieren mucho entre
especímenes (≈45 %, ≈32 %, ≈22 %). Vistas: `bse_low` (base), `bse_high` (coste ≈25x), `se_low`, `se_high`.
Métrica: error absoluto medio en puntos porcentuales (pp), menor es mejor.

## 2. Método B (primario)
Random forest por píxel sobre rasgos de intensidad multiescala (gaussianas, gradiente, hessiano), cada uno
normalizado por rango dentro de la imagen; píxeles muestreados de los especímenes de entrenamiento; la
fracción es la media de las predicciones por píxel; riesgo = ambigüedad del bosque. Implementación congelada
como `trabajo-3.19/candidatos/claude_code_r2.py` (sha256 `7723b0c2…`), `EXTRA=0`, semilla 12345, umbral de
píxel 0,5. La normalización por rango intra-imagen fue el ingrediente decisivo; sin ella el bosque se ancla al
prior del espécimen de entrenamiento. [verificado]

## 3. Protocolo
- Banco interno (solo entrenamiento): entrena con 1 espécimen, valida en otro, rotando los 3 especímenes;
  24 evaluaciones por ejecución = 12 regiones x 2 pliegues (n = 8 filas por espécimen en `resumen.json`). [verificado]
- Controles que imprime cada ejecución: media de entrenamiento 15,36 · siempre bajo 15,67 · siempre alto 14,41 ·
  aleatorio ≈ 14,41–14,43 pp. [verificado]
- Presupuesto: máximo 5 ejecuciones internas por candidato, registradas en `intentos.log`; B declaró
  exactamente 5. [verificado]
- Regla preregistrada de entrada al externo (`PREREGISTRO-MIMO.md`): MAE ≤ 12,5 pp y mejor que B en ≥ 2 de 3
  especímenes. La cumple, por muy poco, un candidato no supervisado (GMM por imagen; B elige el grupo): 12,01 pp
  (semillas 12,02–12,22), 19,4 / 10,4 / 6,2 pp por espécimen. Entra como secundario. [verificado]
- Protocolo externo congelado (`CONGELADO.md`, pendiente del OK del coordinador): una sola pasada de cada uno:
  constante (media de entrenamiento), B `bse_low` (PRIMARIO) y B `bse_high` (secundario, 25x). Sin puerta de
  aceptación (todas refutadas frente al azar); `accept=True` fijo, riesgo reportado; tasa de paradas erróneas
  con tolerancia de 5 pp. [verificado]

## 4. Resultados (internos)
| Método / variante | MAE todas (pp) | AsCast | Q980_0h_WC | Q980_9h_AC | cob. | coste |
| --- | --- | --- | --- | --- | --- | --- |
| media de entrenamiento (control) | 15,36 | — | — | — | — | — |
| siempre bajo / siempre alto / aleatorio | 15,67 / 14,41 / ≈14,4 | — | — | — | — | — |
| **B `bse_low` (primario)** | **13,96** | 15,95 | 10,53 | 15,41 | 1,00 | 0,42 M |
| B `bse_low`, 4 semillas | 14,00 ± 0,07 (13,92–14,09) | — | — | — | 1,00 | 0,42 M |
| B `bse_high` (coste 25x) | 13,20 | 17,24 | 9,26 | 13,10 | 1,00 | 10,49 M |
| B + media 50/50 | 14,66 | — | — | — | 1,00 | — |
| B con rasgos SE+BSE | 14,81 | 20,39 | 9,90 | 14,14 | 1,00 | 0,84 M |
| B + corrección de prevalencia EM | 17,46 | 25,40 | 11,59 | 15,39 | 1,00 | 0,42 M |
| E (mezcla imagen–media + puerta) | 12,79 | 14,76 | 11,13 | 12,49 | 0,17 | 10,0 M |
| A (Otsu + puerta de riesgo) | 14,38 | — | — | — | 0,08 | 10,4 M |
| C (contracción hacia la media) | 15,46 | — | — | — | 0,00 | 0,42 M |
| D (modelo de riesgo ridge) | 15,69 | — | — | — | 1,00 | 1,8 M |

Mediciones de apoyo (verificado): B `bse_low` le gana a la constante de su pliegue en 14/24 filas
(`bse_high`: 18/24); la correlación intra-espécimen con la fracción real es ≈0,2–0,23 con `bse_low` y 0,60 con
`bse_high`; B se aparta de su constante de entrenamiento solo 3,2 pp de media. IoU de píxel de B:
intra-espécimen 0,69 (error 7,2 pp) vs cruzado 0,59 (14,0 pp) — con `bse_high` 0,73 (5,5) vs 0,62 (13,2). Tasa de
paradas erróneas (tolerancia 5 pp): B `bse_low` 0,875, B `bse_high` 0,708, E 0,125 (a cobertura 0,17; MAE de las
aceptadas 18,32).

Resultados externos: MAE constante [EXTERNO] · MAE B `bse_low` [EXTERNO] · MAE B `bse_high` [EXTERNO] ·
por espécimen [EXTERNO] · paradas erróneas [EXTERNO] · cobertura [EXTERNO].

## 5. Resultados negativos (refutados; no repetir)
- Los umbrales globales (Otsu y similares) no superan a la media de entrenamiento; las vistas SE son mucho
  peores (22,9–30,8 pp con umbrales). [verificado]
- Riesgo por estabilidad del umbral / desacuerdo Otsu-vs-ajustado / ruido / contraste: Spearman −0,34 a +0,24;
  los modelos de riesgo ridge tampoco funcionan (D, 15,69 pp, 13 ejecuciones sobre el máximo de 5). [verificado]
- Puertas de aceptación: R3 llegó a 13,44 pp a ≈16x de coste, indistinguible de mejorar al azar al mismo coste
  (13,51 ± 0,21). No sobrevivió ninguna puerta. [verificado]
- Más datos de otras condiciones del microscopio: 14,53–15,01 pp (peor que 13,96). Mezclar B con la media de
  entrenamiento: 14,66. Rasgos SE+BSE concatenados: 14,81 (umbral de refutación preregistrado 13,5). Corrección
  de prevalencia EM: 17,46; corrección de prior por EM: 22,4 pp. [verificado]
- Ambigüedad del bosque como puerta para comprar `bse_high` de forma selectiva: 13,24 vs 13,52 eligiendo al azar
  al mismo coste — diferencia pequeña, exploratoria (Spearman +0,30), no adoptada. [verificado]

## 6. Límites
- El externo NO es independiente: el banco interno rotó los 3 especímenes, así que sus etiquetas ya influyeron
  en la elección de B y en todas las lecciones anteriores. Es una confirmación no independiente; n efectivo = 3,
  sin pruebas de significancia. [verificado, declarado en `CONGELADO.md`]
- La evaluación externa aún no se ha ejecutado (pendiente de OK) → todos los campos [EXTERNO] están en blanco. [verificado]
- Las etiquetas son aproximadas (WEKA + corrección experta); una región de fracción extrema domina el MAE
  (error de 34–51 pp en todos los métodos). Diferencias de ~0,5 pp están dentro del ruido de semilla (≈0,07 pp) y
  de la varianza por región no medida. [verificado / desconocido respectivamente]
- El cambio de signo del sesgo entre especímenes es sobre todo aritmética de dejar un espécimen fuera (un
  predictor constante ya da −17,9 / +1,4 / +16,5 pp); la señal de imagen con `bse_low` es débil. [verificado]
- Desconocido: si B+E suman, si algún rasgo de textura/morfología reduce la deriva entre especímenes, y el
  rendimiento externo real.

## 7. Créditos y herramientas de IA
- Herramientas de IA del reto (según `PROMPTAZO.md`): Claude Code (Anthropic; coordinador, candidato E, auditorías
  del banco) · MiMo Pro `xiaomi-token-plan-sgp/mimo-v2.6-pro` (Xiaomi; candidato B = método B, variantes B2 y este
  resumen) · GPT Astra 6.3 (candidatos A/F) · Claude Fable 5.2 `anthropic/claude-fable-5-2` (candidato C, revisión
  científica) · Nemotron 3 Ultra `nvidia/nvidia/nemotron-3-ultra-550b-a55b` (candidato D, diagnóstico) ·
  Gemini 4 Hydrogen (candidato G) · DeepSeek V4 Pro (candidato H).
- Pila de software: Python, numpy, scipy, scikit-learn (sin scikit-image, sin PyTorch).
