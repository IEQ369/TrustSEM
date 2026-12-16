# Estado del proyecto (actualizado: 16 dic 2026, madrugada, Bolivia)
**Entrega oficial:** jueves 17 dic 23:59 EST (viernes 00:59 Bolivia). **Meta interna:** jueves 20:00 Bolivia.

## Resultados actuales (banco interno: entrena con 1 espécimen; NO es la evaluación final)
| Método | Error (pp) | Coste |
|---|---|---|
| Adivinar la media de entrenamiento | 15,36 | 0 imágenes útiles |
| **B con BSE barata** (principal) | **13,96** | 1× |
| B con BSE cara | 13,20 | 25× |
| No supervisado por imagen (MiMo, secundario) | 12,01 (frágil: ver abajo) | 1× |
| SE+BSE juntas | 14,81 (no sirvió) | 2× |
| Corrección de prevalencia (EM) | 17,46 (no sirvió) | 1× |

Ninguna regla para decidir cuándo pedir la imagen cara superó a elegir al azar.
Con solo 3 especímenes, las diferencias de 1–2 pp no están demostradas.

**Sobre el 12,01:** gana sobre todo en un espécimen, pierde en AsCast y es la mejor de varias variantes. No es el método principal.

## Pendiente
- [ ] Evaluación externa, una sola vez ([conjunto propuesto](trabajo-3.19/CONGELADO.md))
- [x] Gráfico error–coste–cobertura (SaulCr0c0)
- [ ] Hoja de imágenes y observaciones (equipo)
- [ ] Resumen de 1–2 páginas ([borrador](aportes/coordinacion/borradores/))
- [ ] Video de ~2 minutos (borrador de guion)
- [ ] Notebook ejecutable final

Tareas siguientes: [equipo/siguientes-tareas.md](equipo/siguientes-tareas.md).
