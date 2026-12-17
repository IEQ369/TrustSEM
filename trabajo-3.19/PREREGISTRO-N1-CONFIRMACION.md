# Preregistro: auditoría de N1 (regla de dos modos de Fable) en TODAS las imágenes BSE (17 dic ~02:30, escrito ANTES de ejecutar)
**Origen:** agente Fable (raiz_fable) propuso N1 (`candidatos/raiz_n1_fable.py`, copia sin cambios): suavizado gaussiano sigma 4 px, umbral en el punto medio entre los dos modos de gris de la propia imagen, fuera objetos < 1000 px; si no hay dos modos usa la media de las muestras de entrenamiento. Banco interno reproducido por mí: 4,85 pp (AsCast 4,18 / 0h 6,73 / 9h 3,65) [C]. Limitación declarada por Fable: se diseñó después de ver las 12 imágenes con su máscara (no hay imagen independiente).
**Hipótesis:** si N1 captura algo real (dos fases de gris) y no un ajuste a 12 imágenes, debe seguir dando error bajo en las otras ~277 imágenes BSE por muestra (otros kV, aumentos, microscopios, dwell) de los MISMOS 12 campos. (No es prueba independiente de campos; sí de condiciones de imagen.)
**Configuración:** N1 con constantes sin tocar; polaridad (carburo más oscuro) y media de reserva tomadas de las 2 muestras de entrenamiento, como en el banco; imágenes = `datos_extra` detector BSE, recorte 1024, como `robustez.py`. Sin ajustar nada.
**Éxito:** MAE por muestra retenida <= 8 pp en las tres (B congelado dio 12,1 / 11,5 / 12,7 en las mismas imágenes). Informo también: por kV, tasa de reserva (sin dos modos), sesgo con signo.
**Refuta:** cualquier muestra > 12 pp (empata o pierde con B) o tasa de reserva > 25 %.
**No hace:** no usa la prueba apartada (la de 12 regiones externas), no ajusta constantes, no elige entre candidatos. Cualquier uso de N1 en la prueba apartada requiere autorización explícita de el responsable del equipo y se declara post-hoc.

## RESULTADO (17 dic ~02:33; ejecutado una vez, 277 imágenes BSE de los mismos 12 campos, `robustez_n1.py`, `resultados/robustez_n1/filas.csv`)
**Corrección:** arriba cité "B dio 12,1/11,5/12,7" como cifras por muestra; son cifras POR kV (5/10/20). Por muestra B da 14,50 / 6,45 / 15,42 (media 12,13) en esas mismas imágenes.
| | AsCast | Q980_0h | Q980_9h | media |
|---|---|---|---|---|
| N1 (todas las imágenes) | 10,69 | 10,19 | 8,51 | **9,80** |
| N1 sin las que caen a reserva | 8,80 | 10,47 | 6,08 | 8,45 |
| B congelado | 14,50 | 6,45 | 15,42 | 12,13 |
Tasa de reserva (sin dos modos): 13 % / 27 % / 20 % (total 20 %). Por kV: N1 5 kV 17,77 · 10 kV 6,47 · 20 kV 5,46; B 12,14 · 11,46 · 12,73. N1 mejor que B en 62 % de las 277 imágenes. Sesgo con signo N1: +1,6 / +4,7 / +2,0.
**Veredicto según la regla escrita antes:** el criterio de éxito (<= 8 pp en cada muestra) NO se cumple (10,7 / 10,2 / 8,5). Tampoco se cumple la refutación dura (ninguna muestra > 12 pp), pero la tasa de reserva de Q980_0h (27 %) supera el 25 %. Lectura honesta [C para los números, E para la interpretación]: N1 NO queda confirmado al nivel que exigimos; sí mejora a B en media (9,8 frente a 12,1) y de forma clara a 10 y 20 kV (6,5 y 5,5 frente a 11,5 y 12,7), pero falla a 5 kV (17,8; poco contraste, 28-59 % de reservas) y empeora Q980_0h (10,2 frente a 6,45). Las reservas sí marcan donde falla (aviso, no error silencioso) salvo el caso de tres niveles de Fable. No es independiente (mismos 12 campos).
