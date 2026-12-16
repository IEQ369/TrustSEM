# Ronda de pruebas con el promptazo: cómo trabajar

Adjuntos: `RETO-3.19.md` (reto oficial completo), `PROMPTAZO.md` (datos, lo ya probado y la pregunta) y este archivo.
Tu nombre y tu ángulo van en el mensaje. Aquí no solo opinas: **lee, escribe tu código, ejecútalo e informa**.

Estas instrucciones prevalecen sobre `CONTEXTO.md` y `AGENTS.md` en lo que difieran.

## Pasos
1. Lee `trabajo-3.19/candidatos/claude_code_r2.py` (método base) y `trabajo-3.19/candidatos/PLANTILLA.py` (interfaz).
2. ANTES de ejecutar nada, escribe en `borradores/r3_<nombre>/NOTAS.md`, para cada misión: fórmula, signo, parámetros,
   vista (`bse_low` o `bse_high`), por qué tiene sentido físico y qué resultado lo refutaría.
3. Ejecución 1 = misión Medir (`medir.py`). Ejecución 2 = misión Dudar (`dudar.py`: la base cambiando solo `risk`).
   **Esas dos son las que cuentan.** Hasta 3 ejecuciones más SOLO para corregir errores de código, nunca para retocar
   después de ver el resultado. Registra todas. Máximo 5 en total.
4. El banco imprime error, P2, P5, los 6 Spearman riesgo-error y cuánto se mueven las predicciones (dispersión y
   correlación). P5 es exploratorio: ningún resultado confirma nada.
5. Completa `NOTAS.md` (máximo 30 líneas): p, tamaño del efecto en pp, tabla por región, en qué muestra falla y por qué
   crees, verificado / inferido / desconocido.

## Reglas
- Escribe solo en `borradores/r3_<nombre>/`. No leas `RESULTADOS-EXTERNOS.md` ni carpetas `externo*`: ya no deciden nada.
- Nada se ajusta con la muestra de prueba.
- Todo se ejecuta dentro de una CAJA CERRADA (sin internet, sin tu carpeta personal, 4 hilos, 3,5 GB, 15 min).
  Cualquier otro comando se rechaza y tu sesión termina; no encadenes. Pon en la herramienta de terminal un tiempo límite de 900000 ms.
```
mkdir -p borradores/r3_<nombre>
trabajo-3.19/caja.sh r3_<nombre> borradores/r3_<nombre>/analisis.py
trabajo-3.19/caja.sh r3_<nombre> banco borradores/r3_<nombre>/medir.py
```
  La primera forma ejecuta el Python que quieras (numpy, scipy, scikit-learn) pero SIN máscaras: úsala para mirar imágenes,
  probar rasgos o depurar. La segunda es el banco interno y es la única que cuenta como ejecución. Imprime poco.
Para leer archivos usa la herramienta de lectura. NUNCA uses `sed`, `awk`, `cat` encadenado, `;`, `|` ni `&&`: se rechazan y pierdes la sesión. Otra vista se pide con `replay.request("bse_high")`, entrenándola en `fit`.
