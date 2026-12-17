# Preregistro U1: unir los rasgos sin rango de Fable y de NVIDIA (16 dic ~16:00, ANTES de ejecutar)

**Una sola configuración:** 14 rasgos de rango (base) + 5 locales sin rango (NVIDIA) + 8 globales del histograma (Fable).
Mismo bosque, muestreo, umbral 0,5 y vista `bse_low`. Semillas 12345, 1, 2 y 3: son repeticiones, no selección.

**Referencias (media de 4 semillas):** base 14,00 · NVIDIA 12,93 · Fable 13,64 · AsCast de la base 15,95.

**Criterios (sobre la media de las 4 semillas)**
- **Aporta** si MAE <= 12,43 (0,5 pp mejor que la mejor por separado) y correlación por región >= 0,55.
- **Mejora útil** solo si además AsCast <= 17,95 (no más de 2 pp peor que la base).
- En cualquier otro caso no se adopta. No se prueban variantes de la unión.

El método entregado sigue siendo B pase lo que pase: esto es un hallazgo interno, sobre 12 regiones ya muy usadas.

## Resultado (16 dic ~16:07)
MAE medio **12,74** (12,64-12,93) · AsCast **19,75** · correlación +0,62 · dispersión ~0,43.
No llega a <= 12,43 ni cumple AsCast <= 17,95: **no se adopta**.

**Observación NO prerregistrada** (exploratoria): la ambigüedad del bosque de U1 pasa P5 en las 4 semillas
(p = 0,008 / 0,014 / 0,017 / 0,015) y al aceptar el 50 % el error queda en 7,6-9,2 pp. Es la primera vez que una señal
ordena regiones dentro de la muestra de forma estable entre semillas. Reservas: apareció mirando, tras muchas pruebas,
sobre las mismas 12 regiones; las semillas no sustituyen datos nuevos.
