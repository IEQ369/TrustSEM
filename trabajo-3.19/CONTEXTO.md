# CONTEXTO — reto 3.19 "Know when to stop" (lo escribe el coordinador; no lo edites)
**Objetivo:** dado un recorte SEM 1024×1024, devolver la **fracción de área de carburos** (0–1), un riesgo y `accept`. Puedes pedir más vistas (`bse_high`, `se_low`, `se_high`); cuestan dwell×píxeles (alta ≈25× baja). Error en puntos porcentuales (pp), menor es mejor. 12 regiones, 3 especímenes (`AsCast`, `Q980_0h_WC`, `Q980_9h_AC`).
## Contrato (copia `trabajo-3.19/candidatos/PLANTILLA.py` y cámbiale lo necesario)
```python
class Metodo:
    def fit(self, entrenamiento): ...   # .regions (dicts roi/specimen), .image(roi, vista)->uint8 1024², .label(roi)->bool, .especimenes(), .pliegues_internos()
    def decidir(self, replay): ...      # replay.request("bse_low").image -> uint8; devuelve {"fraction": float, "accept": bool, "risk": float}
```
Entorno: `.venvs/sem319/bin/python` (numpy, scipy, scikit-learn; `from reliable_sem.core import normalize, otsu, ThresholdModel`). Sin scikit-image ni PyTorch. **No leas `harness.py`, `core.py` ni candidatos ajenos** salvo que algo falle.
## Probar (solo modo interno; el banco cuenta tus ejecuciones, máximo 5)
`trabajo-3.19/caja.sh <nombre> banco borradores/<nombre>/candidato_<nombre>.py` (caja cerrada; sin `banco` ejecuta tu script libre, sin máscaras)
Compara tu `MAE(todas)` con los controles que imprime. Sesión corta: máximo ~8 turnos, salidas de comandos ≤30 líneas.
## Controles (MAE interno): media de entrenamiento 15,36 · siempre baja 15,67 · siempre alta 14,41 · aleatorio 14,43
## Lecciones vigentes (medidas; no las repitas)
1. Los umbrales (Otsu y similares) no superan a la media; **la media de entrenamiento es difícil de batir**: el error lo domina la diferencia de fracción real entre especímenes (≈45 %, 32 %, 22 %).
2. **Ninguna señal de riesgo por estabilidad/desacuerdo de umbrales funciona** (Spearman ≈ 0). No hagas modelos de riesgo ridge sobre esos rasgos.
3. Lo que más ayudó: clasificador de píxeles (bosque) sobre rasgos multiescala **normalizados por rango dentro de cada imagen**: 14,00 ± 0,07 pp con `bse_low`; con `bse_high` 13,20 pp (correlación intra-espécimen 0,60 vs ~0,2).
4. **Más datos de otras condiciones empeoraron** (14,53–15,01). Mezclar con la media tampoco ayuda a ese bosque (14,66).
5. La vista SE es mala estimadora (23–31 pp con umbrales). La ambigüedad del bosque predice débilmente cuándo ayuda `bse_high` (exploratorio, Spearman +0,30).
6. **Puertas probadas y refutadas:** estabilidad de umbral, desacuerdo de umbrales, modelos de riesgo ridge y ambigüedad del bosque (R3: 13,44 pp a 16× el coste, igual que el azar al mismo coste, 13,51 ± 0,21). No repitas puertas de ese tipo.
## Entrega (en `borradores/<nombre>/`)
`candidato_<nombre>.py` y `NOTA.md` de **máximo 10 líneas**: idea · comando y resultado propio · nº exacto de ejecuciones del banco · una lección · un fallo · verificado/inferido/desconocido.

## Actualización 2026-12-16 (preregistrado, no reintentar)
- IoU B: intra-espécimen 0,69 (error 7,2 pp) vs cruzado 0,59 (14,0 pp) -> el problema es transferir entre especímenes.
- SE+BSE como rasgos: 14,81 pp (refutado). Corrección de prevalencia EM: 17,46 pp (refutado).
- No supervisado de MiMo (GMM por imagen, B elige grupo): 12,01 pp (semillas 12,02-12,22); AsCast 19,4, sigue mal las regiones. Secundario en el externo.
- EXTERNO ya ejecutado (no repetir ni ajustar nada con él): B 11,82; B alta 11,13; no supervisado 12,01; constante 14,26. Ver RESULTADOS-EXTERNOS.md.
- Abstención por riesgo del bosque (PREREGISTRO-RIESGO.md): bse_low 12,37 vs azar 13,96 (p 0,23); bse_high 8,16 vs 13,20, pero
  permutando dentro de cada muestra 9,20 (p 0,25). No repetir esa señal. Flujo actual: FLUJO.md.
- B predice casi un número fijo por muestra (dispersión 0,2). Sin normalización por rango (N1): dispersión 1,14 pero 19,06.
  Resumen de todo por requisito del reto: HALLAZGOS.md.
- Ronda 3 (detalle en ARBOL.md): promete añadir rasgos sin rango JUNTO a los de rango (12,5-14,0; la predicción sigue mejor
  a cada imagen, pero AsCast empeora). Ninguna señal de duda nueva funcionó.
- Unión de ambas (PREREGISTRO-UNION.md): 12,74, AsCast 19,8; no se adopta. Su ambigüedad pasa P5 en 4 semillas (observación
  sin prerregistrar: falta confirmarla con imágenes nuevas).
- La duda de la unión NO se confirma en imágenes nuevas (p 0,22; PREREGISTRO-CONFIRMACION.md).
- Aviso: en bse_low los carburos son MÁS OSCUROS que la matriz en las 12 regiones; no hay inversión de polaridad en AsCast.
