> **RONDA 2: lee primero `trabajo-3.19/LECCIONES.md` (qué se probó, qué falló y tu encargo). No repitas lo que ya falló. Máximo 5 intentos: declara el número exacto.**

# PROMPTAZO — Reto 3.19 "Know when to stop" (arranque con todos los modelos)

> Mismo texto para TODOS los modelos. Cada uno recibe además un **rol** (sección 7). Escrito por Claude Code el 2026-12-15. Ejecutar cada modelo en su mejor versión con esfuerzo **medio**.

## 1. Misión (léela entera)
Construir un **candidato** que, para cada región de microscopía SEM de fundición de alto cromo, devuelva: (a) la **fracción de área de carburos** (0–1), (b) una **señal de riesgo** y (c) una **decisión** `accept` (aceptar la medición) basada en lo observado. Puede pedir más vistas de la misma región (`bse_high`, `se_low`, `se_high`), pero cada una cuesta (dwell × píxeles).
**Meta de esta fase:** una primera línea base propia, medida de forma honesta. No es la solución final.

## 2. Datos y límites (verificados)
12 regiones · 3 especímenes (`AsCast`, `Q980_0h_WC`, `Q980_9h_AC`) · 4 vistas por región (`bse_low`, `bse_high`, `se_low`, `se_high`) · imágenes `uint8` 1024×1024 · etiquetas = máscaras booleanas (WEKA + corrección experta, aproximadas). Tolerancia de error: **5 puntos porcentuales**.
Coste: `dwell_s × 1e6 × píxeles`; low = 0,3 o 0,5 µs, high = 10 µs (≈20–33× más caro). Es un proxy, no tiempo real ni dosis.

## 3. Lo que ya se sabe (no lo repitas, supéralo)
Error absoluto medio (pp), validación dejando fuera un espécimen, método Otsu: media de entrenamiento **14,26** · siempre bajo 15,67 · siempre alto 14,41 · aleatorio 14,43 · puerta de calidad del starter 15,09. **La media de entrenamiento le gana a todo lo basado en imagen.**
Diagnóstico oficial agregado (Otsu): con la vista BSE baja solo 3/12 regiones quedan dentro de 5 pp; con la alta, 4/12; la vista SE es mucho peor (22,9 y 30,8 pp de error medio). Interpretación: los errores parecen **sesgos sistemáticos** de la segmentación, no solo ruido. Hipótesis a probar, no resultados: las etiquetas salen de un clasificador de píxeles multiescala (WEKA), así que un clasificador así, entrenado con los especímenes de entrenamiento, puede acercarse más que un umbral global; y la media de entrenamiento sugiere probar una **contracción** hacia ella.

## 4. Reglas que no se negocian
1. **Cero fuga de datos.** `fit()` solo ve regiones de entrenamiento; ningún parámetro, umbral, polaridad ni puerta de aceptación se ajusta con el espécimen retenido. Congelar decisiones antes de evaluar.
2. **Solo se evalúa con el banco común** `trabajo-3.19/harness.py` y **solo en modo `--interno`** (valida con especímenes de entrenamiento). El modo externo lo corre Claude Code **una sola vez, al final**. No lo corras tú.
3. No uses nada fuera de los datos del reto y de `scikit-learn`, `scipy`, `numpy`, `scikit-image` (si está) y la biblioteca estándar. Sin redes neuronales grandes, sin descargas, sin red.
4. No escribas fuera de `borradores/<tu_nombre>/`. No toques `AGENTS.md`, `CLAUDE.md`, `SPEC.md`, `notas/`, `paie/`, `.claude/`. No hagas `git push`. No leas `docs/` ni `.env` ni el repo privado del equipo.
5. **No afirmes nada que no hayas ejecutado.** Separa siempre *verificado / inferido / desconocido*. Rechazar casi todo para bajar el error es trampa: reporta la **cobertura** junto al error.
6. Honestidad estadística: son 3 especímenes; no hables de significancia ni de garantías; las vistas están correlacionadas, no promedies sus incertidumbres como si fueran independientes.

7. **Permisos en modo no interactivo:** todo lo que no esté permitido se **rechaza solo** y la ejecución puede terminar. Para leer archivos usa la herramienta de lectura (no `cat`/`grep`). Comandos de terminal permitidos: `PYTHONDONTWRITEBYTECODE=1 .venvs/sem319/bin/python trabajo-3.19/harness.py <tu candidato> --interno [--salida borradores/<nombre>]`, `py_compile`, `ls`, `wc`, `head`, `find` (sin `-exec` ni `-delete`) y `git status/diff/log`, `cat`/`tail` de archivos del proyecto, y `.venvs/sem319/bin/python trabajo-3.19/analizar_filas.py` (diagnóstico entre candidatos; **no** puedes ejecutar otro Python suelto ni heredocs). `mkdir -p borradores/<nombre>` también está permitido (la herramienta de escritura además crea carpetas sola). **No encadenes comandos con `||`, `&&`, `;` ni uses `echo`: se rechazan y tu ejecución termina. Para ver el contenido de un archivo (por ejemplo un `filas.csv`) usa la herramienta de lectura.** No intentes nada más.

## 4b. Mapa del proyecto (NO explores: todo está aquí)
- Python del proyecto: `.venvs/sem319/bin/python` — tiene numpy, scipy, scikit-learn 1.10, matplotlib, Pillow y `reliable_sem` ya instalado (`from reliable_sem.core import ThresholdModel, normalize, otsu, iou`). **No hay scikit-image ni PyTorch.** No busques paquetes ni rutas: `find`/`ls` en `site-packages` no hace falta.
- Código del starter (solo lectura): `repos/michack3-reliable-sem/src/reliable_sem/core.py` (Dataset, Replay, ThresholdModel, QualityGate) y `benchmark.py`.
- Banco de pruebas: `trabajo-3.19/harness.py`. Ejemplos de interfaz: `trabajo-3.19/candidatos/PLANTILLA.py` y `ejemplo_otsu.py`. **No mires `claude_code.py`** (para que tu candidato sea independiente).
- Los datos los maneja el banco; no abras los `.npy` directamente. Lee archivos con la herramienta de lectura, no con `cat`.

## 5. Interfaz del candidato (ver `trabajo-3.19/candidatos/PLANTILLA.py`)
```python
class Metodo:
    def fit(self, entrenamiento): ...           # entrenamiento.regions / .image(roi, vista) / .label(roi) / .pliegues_internos()
    def decidir(self, replay) -> dict: ...      # replay.request("bse_low") -> .image (uint8); devuelve {"fraction": float, "accept": bool, "risk": float}
```
Importa el starter con `from reliable_sem.core import ThresholdModel, normalize, otsu, iou` (ya está en el PATH del banco).

## 6. Cómo probar (puedes ejecutarlo tú; es solo interno)
```bash
.venvs/sem319/bin/python trabajo-3.19/harness.py borradores/<tu_nombre>/candidato_<tu_nombre>.py --interno
```
Compara tu `MAE(todas)` con `training_mean` y `always_high` que imprime. Si no los superas, **dilo**: un resultado negativo bien explicado es válido. Máximo **5 intentos** de refinamiento y declara cuántos hiciste (cada intento extra es una forma de sobreajustar).

## 7. Roles (cada modelo hace uno; no copies al resto)
| Modelo | Rol y qué construir |
| --- | --- |
| **Claude Code** (coordinador) | Integra, corre el banco, audita fugas, congela y evalúa el externo una sola vez. Construye el candidato **E**: contracción hacia la media + puerta de aceptación. |
| **ChatGPT Astra `openai/gpt-6-astra`** (también funciona `openai/gpt-6.3-astra`) | Candidato **A "TrustSEM del council"**: Otsu como estimador, riesgo = max(|f_Otsu − f_umbral ajustado|, sensibilidad a ±0,05 del umbral); `accept` si riesgo ≤ 0,05 (hipótesis a evaluar); si no, pide `se_low` **solo como señal de desacuerdo, no como estimador**, y luego `bse_high`. |
| **MiMo `xiaomi-token-plan-sgp/mimo-v2.6-pro`** | Candidato **B "clasificador de píxeles"**: random forest o similar sobre características multiescala (gaussianas, gradiente, Hessiano) del `bse_low`, entrenado con píxeles muestreados de los especímenes de entrenamiento; fracción = media de la predicción; riesgo = incertidumbre del bosque. CPU, rápido. |
| **NVIDIA `nvidia/nvidia/nemotron-3-ultra-550b-a55b`** (gratis, nivel de pruebas) | Candidato **D "modelo de riesgo supervisado"**: con *cross-fit* entre los especímenes de entrenamiento, aprender a predecir el **error de la fracción** (regresión ridge sencilla) a partir de rasgos como sensibilidad al umbral, desacuerdo Otsu/umbral ajustado, ruido y contraste; `accept` si el error predicho ≤ τ fijado solo con entrenamiento; `se_low` solo como señal; luego `bse_high`. Máx. 40 peticiones/min: no lances varias a la vez. |
| **Claude Fable 5.2 `anthropic/claude-fable-5-2`** | **Fase 1 (ahora): candidato C**, el más fundamentado: un estimador de fracción con contracción hacia la media de entrenamiento (peso elegido con cross-fit entre especímenes de entrenamiento) y política secuencial con regla de parada explícita. **Fase 2 (después, cuando existan A, B, D y E): revisión científica** de los demás (fugas, estadística, supuestos), en una segunda ejecución con otro encargo. |

## 8. Qué entregar (en `borradores/<tu_nombre>/`)
1. `candidato_<tu_nombre>.py` (cumple la interfaz y corre con el banco).
2. `NOTAS.md` (≤ 25 líneas): idea, qué probaste de verdad, resultado del banco **interno** vs `training_mean`/`always_high`, número de intentos, qué falló, supuestos y límites, **verificado / inferido / desconocido**.
3. Nada más. No presentes resultados externos ni cifras que no hayas ejecutado.

## 9. Criterio de éxito de esta fase
Un candidato es **prometedor** si, en el banco interno, mejora el MAE frente a `training_mean` y `always_high` **sin** rechazar casi todo (cobertura razonable) y sin gastar mucho más que `always_low`. Si ninguno lo logra, la fase termina con un diagnóstico honesto de por qué.
