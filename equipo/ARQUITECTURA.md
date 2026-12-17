# Arquitectura de TrustSEM

## Idea
Un sistema que, para cada región de una muestra, **pide imágenes (cada una cuesta), estima la fracción de carburo, dice cuánto duda y decide**. Se evalúa dejando fuera especímenes que no vio al entrenar.

## Flujo
```mermaid
flowchart LR
    D[(Datos procesados<br/>48 imágenes + 12 máscaras)] --> H[harness.py<br/>banco de pruebas]
    H -- solo especímenes de entrenamiento --> F[Metodo.fit]
    H -- región anónima --> R[Replay<br/>entrega vistas y suma coste]
    F --> M[Metodo.decidir]
    R -- request vista --> M
    M -- fraction, risk, accept --> E[Evaluador<br/>usa la máscara DESPUÉS]
    E --> S[(filas.csv, resumen.json,<br/>intentos.log)]
```

## El método principal (B)
```mermaid
flowchart LR
    I[BSE barata] --> N[Normalizar<br/>percentiles 1-99] --> X[14 rasgos por píxel<br/>suavizados, bordes, textura<br/>pasados a rango 0-1] --> RF[Random forest<br/>120 árboles, clases balanceadas] --> P[Probabilidad por píxel] --> Fr[fraction = píxeles con p > 0.5]
    P --> Ri[risk = promedio de 4p·1-p]
```
B siempre acepta (`accept=True`): ninguna regla de decisión probada superó a elegir al azar, así que no hay puerta activa.

## Piezas
| Pieza | Archivo | Qué hace |
|---|---|---|
| Datos | `datos/datos_procesados.zip` | imágenes `.npy`, máscaras e `index.json` |
| Lectura y coste | starter oficial (`reliable_sem.core`: `Dataset`, `Replay`) | coste = suma de dwell (µs) × píxeles por vista distinta; repetir una vista es gratis |
| Banco de pruebas | `trabajo-3.19/harness.py` | entrena, prueba, calcula controles y registra cada intento |
| Candidatos | `trabajo-3.19/candidatos/` | cada uno es una clase `Metodo` |
| Diagnóstico | `trabajo-3.19/diagnostico_iou.py` | IoU dentro del espécimen vs entre especímenes |
| Datos extra (opcional) | `trabajo-3.19/datos_extra.py` | dataset completo, solo especímenes de entrenamiento |

## Contrato de un candidato
```python
class Metodo:
    def fit(self, entrenamiento):   # .regions, .image(roi, vista), .label(roi)
        ...
    def decidir(self, replay):      # replay.request("bse_low" | "bse_high" | "se_low" | "se_high")
        return {"fraction": 0.3, "accept": True, "risk": 0.2}
```

## Cómo se evita hacer trampa
- `fit` solo ve los especímenes de entrenamiento; pedir otra región lanza `PermissionError`.
- `decidir` recibe una región anónima y sin máscara; la máscara solo la usa el evaluador, después.
- Es una barrera de interfaz para no equivocarse, **no** una caja de seguridad.
- **Modo `--interno`:** entrena con 1 espécimen y prueba en otro, rotando. Sirve para elegir.
- **Sin `--interno` (externo):** entrena con 2 y prueba en el tercero. Una sola vez, al final ([plan congelado](../trabajo-3.19/CONGELADO.md)).

## Límites
3 especímenes, 12 regiones y etiquetas aproximadas. Como el modo interno rota los 3, la evaluación externa no es totalmente independiente.
