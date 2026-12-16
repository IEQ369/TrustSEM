# LECCIONES de la ronda 1 (leer ANTES de proponer nada) — 2026-12-15

Banco interno (entrena con 1 espécimen, valida en otro). Controles: training_mean 15,36 · always_low 15,67 · always_high 14,41 · aleatorio 14,43 pp.

## Resultados verificados por Claude (misma tabla para todos)
| Candidato | MAE(todas) | cobertura | MAE(aceptadas) | coste medio | intentos declarados |
| --- | --- | --- | --- | --- | --- |
| E Claude: mezcla imagen–media + puerta de inestabilidad | **12,79** | 0,17 | 18,32 | 10,0 M | 1 |
| B MiMo: random forest sobre rasgos multiescala normalizados por rango | 13,96 | 1,00 | 13,96 | **0,42 M** | 5 |
| A GPT: Otsu + riesgo = máx(desacuerdo, sensibilidad), τ = 0,05 | 14,38 | 0,08 | **51,05** | 10,4 M | 2 |
| C Fable: contracción hacia la media con cross-fit | 15,46 | 0,00 | — | 0,42 M | 2 |
| D Nemotron: riesgo supervisado (ridge) | 15,69 | 1,00 | 15,69 | 1,8 M | **13** (¡el máximo era 5!) |

## Lo que se SABE (verificado) — no lo repitas
1. **Ninguna señal de riesgo basada en la estabilidad del umbral, el desacuerdo Otsu/umbral ajustado, ruido o contraste funciona** (A, C, D, E, y lo dice B): las regiones aceptadas tienen igual o más error que el conjunto. El sesgo es compartido entre métodos, así que su desacuerdo no lo delata. **Un modelo de riesgo ridge sobre esos rasgos tampoco (D, 13 intentos).**
2. Las vistas SE son mucho peores que BSE para estimar la fracción con umbrales globales (23–31 pp).
3. Pedir `bse_high` casi nunca compensa su coste (≈ 25× el de `bse_low`) con estos estimadores.
4. **La deriva entre especímenes domina:** la definición de "carburo" cambia de un espécimen a otro. Un bosque entrenado con un espécimen se ancla a su prior (B, intento 1: 17,8 pp); la corrección de prior por EM **empeora** (22,4 pp).
5. Lo que SÍ mejoró algo: **normalizar por rango dentro de cada imagen** (B) y **mezclar la estimación de imagen con la media de entrenamiento** (E). Ambos mejoran en los 3 especímenes frente a la media (diferencias de 1–3 pp; sin significancia con n = 3).

## Diagnóstico entre candidatos (`analizar_filas.py`, 21:30) — verificado
6. **El sesgo cambia de signo según el espécimen:** los 5 candidatos subestiman uno (−10 a −18 pp) y sobreestiman los otros dos (+4 a +19 pp). Señal de que la relación imagen→etiqueta depende del espécimen, no solo del ruido.
7. **Las fracciones reales difieren mucho entre especímenes** (uno ronda 32–62 %, otros 19–42 %): un estimador anclado a su espécimen de entrenamiento falla de forma sistemática en el otro.
8. **Una región de fracción extrema domina el MAE** (error de 34–51 pp en todos los métodos). Las puertas de aceptación basadas en estabilidad **aceptaron justo esa**: la estabilidad es alta donde el histograma es limpiamente bimodal, aunque la etiqueta no coincida.
9. **El riesgo no ordena el error:** Spearman entre −0,34 y +0,24 en los cinco candidatos.
10. **Mezclar con la media NO mejora a B:** GPT (F) midió B+media 50/50 = 14,66 pp frente a B solo = 13,96 pp. La "mezcla ayuda" de E no se transfiere a B.
11. Usar `bse_high` con B+media: 14,28 pp (0,38 pp mejor que con `bse_low`) a ≈25× el coste: no compensa.

12. **Más datos de otras condiciones NO ayudaron** (Claude, R2-2): añadir 30 imágenes BSE por espécimen de entrenamiento de otros microscopios/voltajes empeoró a B de 13,96 a 15,01 pp, en los 3 especímenes. No lo repitas tal cual; se prueba solo con el mismo microscopio.

## CORRECCIONES tras la consulta 01 a Fable (21:25; verificadas por Claude con `analizar_vs_constante.py`)
- **Lección 6 matizada:** el "cambio de signo" es **sobre todo aritmética** de dejar un espécimen fuera cuando sus fracciones medias difieren (AsCast ≈ 45 %, Q980_0h ≈ 32 %, Q980_9h ≈ 22 %). Un predictor **constante** (la media del espécimen de entrenamiento) ya da sesgos −17,9 / +1,4 / +16,5 pp. Los candidatos se parecen mucho a esa constante: **B se aparta de ella solo 3,2 pp de media**; Fable (C) 0,4 pp.
- **Lección 8 y la sección 4 del diagnóstico retiradas como evidencia:** los "sin vista alta" (n = 2) de E y GPT eran exactamente la región extrema, así que esa comparación mide regiones, no vistas. "Las puertas aceptaron la peor región" es **una anécdota** (2–4 filas de 24), no un mecanismo probado.
- **"Los 5 coinciden" no son 5 confirmaciones:** comparten pliegues, prior y la región extrema.
- **El orden E < B < A no es defendible:** sin la región extrema, MAE (pp): E 10,06 · A 11,05 · B 12,15 · D 12,47 · C 13,55 (la constante: 13,61). A pasa por delante de B. Aun así E y B quedan por debajo de la constante sin esa región.
- **Ventaja sobre la constante, por pliegue (24 filas):** E 14/24, A 14/24, B 14/24, D 11/24, C 2/24. Con 14/24 = 58 % no hay evidencia firme. **Correlación dentro de espécimen** (¿ordena las 4 regiones por su fracción real?): B 0,23 · E 0,07 · A 0,07 · D −0,13 · C −0,50 → señal de imagen **débil**.
- **Datos extra (R2-2):** 1,05 pp puede ser ruido (no se conoce la varianza entre semillas del bosque); además son imágenes del mismo espécimen de entrenamiento: no añaden diversidad de espécimen, solo re-ponderan.
- **Mismo banco para diagnosticar, redactar encargos y elegir** → las lecciones son mediciones, no generalizaciones.
- **Siguiente por consejo de Fable:** medir cada candidato contra la constante de su pliegue (no solo por MAE global) y repetir B con varias semillas antes de creer diferencias de ~1 pp.

13. **Medido (Claude):** el ruido de semilla del bosque B es ~0,07 pp (4 semillas: 13,92–14,09; media 14,00). **B con `bse_high` = 13,20 pp**: 0,76 pp mejor que con `bse_low` a ≈25× el coste (mejora en 2 de 3 especímenes, empeora en uno).

14. **EXPLORATORIO (una sola mirada, 24 filas = 12 regiones × 2 pliegues; confirmar antes de creerlo):** con B, `bse_high` da correlación intra-espécimen **0,60** (con `bse_low` ~0,2) y le gana a la constante en **18/24** filas (con `bse_low` 14/24): la vista cara trae **señal de imagen real**, aunque el error absoluto baje poco (13,20 vs 14,00 pp) porque domina el desfase entre especímenes. La **ambigüedad del bosque** (riesgo de B en `bse_low`) predice débilmente cuándo ayuda la vista cara (Spearman +0,30) y el error (+0,24), en el sentido correcto. Mejorar solo las 12 filas de mayor ambigüedad da 13,24 pp frente a 13,52 pp si se eligen al azar (y 13,20 mejorando todas), a ≈13× en vez de 25× el coste. **Diferencia pequeña y no confirmada.**

## Lo que NO se sabe
- Si combinar B + E suma. Si B ayuda con `bse_high`. Si algún rasgo de textura o morfología reduce la deriva.
- El rendimiento externo (entrenando con 2 especímenes): el banco interno no ejercita el cross-fit entre especímenes.

## Errores de proceso a no repetir
- **Pasarse del máximo de 5 intentos** (D hizo 13): cada intento extra ajusta al banco. Declarar el número exacto y parar.
- Presumir una mejora de 0,03 pp: está dentro del ruido.
- Explorar con `find`/`cat` en vez de leer el mapa del PROMPTAZO (4b).
- Copiar el sesgo del enunciado: 3 de 4 candidatos giraron en torno a Otsu porque el prompt lo puso en primer plano. **En la ronda 2 se piden enfoques distintos.**

## Ronda 2: encargos (cada uno puede LEER las notas y candidatos de la ronda 1; sigue prohibido el modo externo)
Carpeta de entrega: `borradores/<nombre>_r2/` con `candidato_<nombre>_r2.py` y `NOTAS.md`. **El banco cuenta tus ejecuciones en `trabajo-3.19/resultados/intentos.log` (tú no puedes editarlo): máximo 5 por candidato; si pasas de 5, tu resultado no se considera.**
| Nombre | Modelo | Encargo | No hagas |
| --- | --- | --- | --- |
| `gpt` | GPT Astra 6.3 | **F**: tomar el estimador de B (`borradores/mimo/candidato_mimo.py`) y combinarlo con contracción hacia la media (peso por cross-fit entre especímenes de entrenamiento); probarlo también sobre `bse_high`. | Riesgos basados en estabilidad del umbral. |
| `mimo` | MiMo Pro | **B2**: reducir la deriva entre especímenes (otras normalizaciones, rasgos de textura o morfología, sin anclarse al prior del espécimen); **un** cambio por intento para poder atribuir la mejora. | Repetir lo de LECCIONES 1 y 4. |
| `gemini` | Gemini 4 Hydrogen | **G**: un enfoque distinto al bosque y a Otsu: mezcla gaussiana de 2–3 clases por imagen con un prior aprendido en entrenamiento, o granulometría/morfología del contraste. | Copiar candidatos previos. |
| `deepseek` | DeepSeek V4 Pro | **H**: **regresión directa de la fracción** desde el histograma de intensidades normalizado por rango (sin segmentar), con regularización fuerte (ridge/PLS) y cross-fit entre especímenes. Familia distinta a G. | Segmentar con umbrales; modelos de riesgo ridge. |
| `nvidia` | Nemotron 3 Ultra | **Diagnóstico, no candidato**: ¿en qué regiones y vistas falla cada método? ¿existe alguna regla que prediga cuándo `bse_high` ayuda? Solo con los `filas.csv` de `trabajo-3.19/resultados/*_interno/` y `borradores/*/filas.csv`. Entrega `DIAGNOSTICO.md`. | Más modelos de riesgo ridge. |
| `fable` | Fable 5.2 (con OK de gasto, **después** de que existan los candidatos) | Revisión científica de B, E, F, G, H y de la regla de decisión: sesgo de selección, fugas, qué conclusión es defendible. Entrega `REVISION.md`. | Escribir un candidato nuevo. |
Regla del ganador (fijada antes de mirar): menor MAE medio que **no empeore frente a la media de entrenamiento en ningún espécimen**; empate → el más barato y simple.
