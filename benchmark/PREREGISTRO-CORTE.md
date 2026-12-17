# Corte ideal (2026-12-16, escrito ANTES de ejecutar). Exploratorio, solo desarrollo; no toca el 11,82.
- Corte ideal = umbral sobre intensidad BSE barata normalizada y suavizada (sigma 2) que maximiza IoU con la máscara.
- Hay patrón simple si su desviación <= 0,05 o si aumento o ataque explican >= 50 % de su varianza.
- R1 (1 parámetro): corte = media de los cortes ideales de las imágenes de entrenamiento. R2 (solo si aumento/ataque explica >= 50 %):
  media por ese grupo. Desarrollo: entrena 1 espécimen, prueba los otros dos (24 filas).
- Se acepta solo si MAE < 13,96 y no empeora a B en ningún espécimen de prueba. Si no, se cierra la línea; sin variantes.

## Resultado
Sin patrón: desviación del corte 0,133; aumento explica 3 %, ataque 22 %, espécimen 58 % (no estimable sin etiquetas).
R1: 22,14 pp (B: 13,96) -> REFUTADO. Línea cerrada, sin variantes.
