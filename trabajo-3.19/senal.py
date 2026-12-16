"""¿El `risk` de un candidato sirve para abstenerse? Mismas pruebas P2 y P5 de PREREGISTRO-RIESGO.md, sobre filas internas.

P2: aceptar la mitad de menor riesgo frente a una mitad al azar.
P5: lo mismo, pero el azar solo mezcla el riesgo entre regiones de la misma muestra (¿detecta mediciones o muestras?).
Uso suelto: python trabajo-3.19/senal.py <carpeta_o_filas.csv>. El banco lo imprime solo en modo --interno.
"""
import csv
import sys
from pathlib import Path

import numpy as np

SORTEOS = 20000


def movimiento(filas):
    """¿La predicción cambia con la imagen? Dispersión pred/verdad y correlación media dentro de cada grupo de 4."""
    disp, corr = [], []
    for i in range(0, len(filas), 4):
        p = np.array([float(f["fraction"]) for f in filas[i:i + 4]])
        v = np.array([float(f["verdad"]) for f in filas[i:i + 4]])
        disp.append(p.std() / v.std() if v.std() else 0.0)
        corr.append(float(np.corrcoef(p, v)[0, 1]) if p.std() and v.std() else 0.0)
    return (f"predicción frente a verdad por grupo: dispersión {np.mean(disp):.2f} (base 0,20), "
            f"correlación media {np.mean(corr):+.2f} (base +0,25)")


def informe(filas):
    if len(filas) != 24:
        return f"riesgo: sin evaluar (se esperan 24 filas internas, hay {len(filas)})"
    riesgo = np.array([float(f["risk"]) for f in filas])
    error = np.array([float(f["error_pp"]) for f in filas])
    if not np.isfinite(riesgo).all() or np.ptp(riesgo) == 0:
        return "riesgo: sin señal (constante o ausente)"
    # El banco da grupos de 4 (una muestra de prueba); dos grupos seguidos comparten la muestra excluida.
    grupos = [list(range(i, i + 4)) for i in range(0, 24, 4)]
    por_entrenamiento = {}
    for i in range(0, 6, 2):
        a, b = grupos[i], grupos[i + 1]
        por_entrenamiento.setdefault(filas[b[0]]["specimen"], []).append(a)  # a se entrenó con la muestra de b
        por_entrenamiento.setdefault(filas[a[0]]["specimen"], []).append(b)
    rng = np.random.default_rng(0)
    visto, azar, dentro = [], np.zeros(SORTEOS), np.zeros(SORTEOS)
    for dos in por_entrenamiento.values():
        idx = np.concatenate(dos)
        e, r = error[idx], riesgo[idx]
        visto.append(e[np.argsort(r, kind="stable")[:4]].mean())
        azar += e[np.argsort(rng.random((SORTEOS, 8)), axis=1)[:, :4]].mean(axis=1)
        mezcla = np.concatenate([rng.permuted(np.tile(riesgo[g], (SORTEOS, 1)), axis=1) for g in dos], axis=1)
        dentro += e[np.argsort(mezcla, axis=1, kind="stable")[:, :4]].mean(axis=1)
    n = len(por_entrenamiento)
    azar, dentro, obs = azar / n, dentro / n, float(np.mean(visto))
    p2, p5 = np.mean(azar <= obs + 1e-9), np.mean(dentro <= obs + 1e-9)
    from scipy.stats import spearmanr
    rho = [spearmanr(riesgo[g], error[g]).statistic if np.ptp(riesgo[g]) and np.ptp(error[g]) else 0.0 for g in grupos]
    return (f"riesgo-error por grupo (Spearman): {' '.join(f'{x:+.2f}' for x in rho)}\n"
            f"riesgo, abstenerse al 50 %: aceptadas {obs:.2f} pp (todas {error.mean():.2f})\n"
            f"  P2 frente a azar {azar.mean():.2f} (p={p2:.3f}) | P5 mezclando dentro de la muestra {dentro.mean():.2f} (p={p5:.3f})")


if __name__ == "__main__":
    ruta = Path(sys.argv[1])
    ruta = ruta / "filas.csv" if ruta.is_dir() else ruta
    print(informe(list(csv.DictReader(ruta.open()))))
