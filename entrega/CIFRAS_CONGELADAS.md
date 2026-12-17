# Cifras congeladas para PDF, README, notebook y video (17 dic 2026 ~14:35; fuente de verdad única)
Todo número publicado debe salir de esta tabla. Estado: **C** = confirmatorio (prueba apartada, una vez; n = 3 muestras, 12 campos, no independiente) · **E** = exploratorio (banco interno / mismas imágenes en otras condiciones; diseñado viendo los datos) · **R** = refutado. pp = puntos porcentuales; MAE salvo indicación = media macro por muestra.
| # | Afirmación | Cifra | Fuente | Estado |
|---|---|---|---|---|
| 1 | Constante (media de entrenamiento) | 14,26 (17,91 / 8,33 / 16,53) | `externo_resumen.txt`, `externo_B_*/filas.csv` | C |
| 2 | Bosque B, vista barata | **11,82** (14,85 / 4,53 / 16,07), coste 0,42 M | `externo_B_baja` | C |
| 3 | B, vista cara | 11,13 (17,04 / 3,74 / 12,61), 10,49 M la vista cara sola; el starter cobra barata+cara = 10,91 M (≈25–26×; 20× Vilella, 33× Nital) | `externo_B_alta`, `benchmark.py` | C |
| 4 | Controles Otsu del starter | siempre barata 15,67 · siempre cara 14,41 · mejora aleatoria 14,43 · puerta de calidad 15,09 · con abstención 35,33 (acepta 4/12) | `reproduccion/comparadores.md` | C |
| 5 | Dentro de 5 pp con ambas vistas | 3/12 (las mismas 3 de Q980_0h); la vista cara mejora 6 regiones y empeora 6; ganancia media 0,69 | `externo_B_*` | C |
| 6 | Predicción sigue a la verdad | dispersión dentro de muestra 0,2× (banco interno) y 0,51× (apartada); Pearson −0,31 | `externo_B_baja`, banco interno | C/E |
| 7 | Una constante entre 23,5 % y 40,0 % iguala o supera a B | MAE de la constante ≤ 11,82 | `externo_B_baja/filas.csv` (verdad 19,3–62,0 %) | C (a posteriori) |
| 8 | B en el banco interno | 13,96 (15,95 / 10,53 / 15,41) | `claude_code_r2_R2-1` | E |
| 9 | N1 (regla de dos modos, sin entrenar) | interno 4,85 agrupado (con 2 filas de reserva; 4,20 agrupado sin ellas, 4,26 macro por muestra; son 12 mediciones) | `raiz_n1_interno` | E |
| 10 | N1 en 277 imágenes BSE (mismos 12 campos) | **9,80** (10,69 / 10,19 / 8,51) frente a B 12,13 (14,50 / 6,45 / 15,42); por kV N1 5 kV 17,77 · 10 kV 6,47 · 20 kV 5,46; B 12,14 · 11,46 · 12,73 | `robustez_n1`, `robustez` | E |
| 11 | N1 en 114 teselas fuera del recorte central (11 de 12 campos, 2 cuadros por campo) | macro **7,79** (AsCast 12,37 / Q980_0h 7,64 / Q980_9h 3,35) frente a 17,84 del control; cumple ≤ 8 por la media macro, no por muestra | `campana_final/e2_teselas.csv` | E |
| 12 | Reserva de N1 ("sin dos modos") | 20 % de las 277 (5 kV 44 %, 10 kV 12 %, 20 kV 4 %); a 5 kV falla; NO es un detector de errores (circular) | `robustez_n1` | E |
| 13 | Red preentrenada ajustada (U-Net + MicroNet) | interno 8,12 (3 semillas propias 8,43 / 8,05 / 7,87; agente 8,20) | `audit_n1red_*` | E |
| 14 | N6c (MiMo) | interno 10,59, pero 12,92 en las 277: refutado | `robustez_n6c` | R |
| 15 | Techo de pedir otra vista (BSE bajo vs alto), promedio agrupado por pares | 1,30 (interno) · 1,03 (B) · 1,33 (N1) en 136 pares (por muestra 0,14–2,46, no es un límite por muestra); el dwell alto es peor en media (B 12,39 vs 11,88; N1 10,11 vs 9,50) | `autonomia_hc_ha.py` | E |
| 16 | Oráculos retrospectivos (aciertos ≤ 5 pp de 136 pares) | B barata 29 · N1 barata 59 · N1 eligiendo vista 69 · elegir entre B y N1 sobre la barata 76 · todo 90 | análisis de GPT, verificado | E (no es una política) |
| 17 | Política de 3 decisiones (`claude_code_decide.py`) | acepta 13/24; error agrupado 14,34 vs azar 13,77 (p = 0,67); **promedio oficial por muestra 13,46 y 75,0 % de aceptadas erróneas** (84,6 % agrupado); aceptadas 14,34 vs abstenidas 11,41 | `claude_code_decide_interno` | E (experimental, sin ventaja) |
| 18 | Señales de autonomía | I1 R (interno p = 0,935) · I2 R (cobertura 26,1 %) · D1 inconcluso (p = 0,058; +2,88 pp; U-Net 19,82 en esas imágenes) · bandera inconclusa · E1 R · > 50 señales tratadas; solo 2 llegaron a imágenes nuevas y NINGUNA se confirmó (varias son informes de agentes sin reproducir: D2, D2d, D3, TTA; otras nunca se ejecutaron) | `PREREGISTRO-AUTONOMIA.md`, `confirmacion*` | R/inconcluso |
| 19 | Física de las imágenes (contar píxeles oscuros con máscara; MEDIANAS) | BSE 10,7 · SE 28,4 · InLens 32,1 (medias 12,6 / 29,4 / 32,5); BSE por kV 5 kV 18,9 · 10 kV 12,4 · 20 kV 5,0 (media 7,3); 20 kV gana a 5 kV en 88 % de 86 pares, a 10 kV en 68 % de 92 (50 % en AsCast) | `patrones/fisica.csv` | E |
| 20 | El mensurando depende del kV | fracción de N1 baja 4,38 pp de 10 a 20 kV en el 85 % (66/78) de los pares del mismo campo con dos modos en ambos | `robustez_n1` | E |
| 21 | Recorte oficial vs campo completo | AsCast 45,4 % vs 32,4 %; AsCast Detail Nital 62,0 % → 30,4 % | máscaras del dataset completo | E |
| 22 | Escala | píxel mediano 74 nm (Overview) y 13,5 nm (Detail): los filtros en píxeles no son físicamente iguales | `patrones/fisica.csv` | E |
| 23 | Carburos secundarios | solo anotados (verde) en las máscaras Detail de Q980; no se afirma que causen el sesgo (E1 refutada) | `PREREGISTRO-AUTONOMIA.md` | R |
| 24 | Techo de elegir kV (oráculo, 92 pares 10 vs 20 kV del mismo campo, N1) | 6,43 → 5,46 pp; oráculo 3,21; techo **3,22 pp** (frente a 1,33 del dwell); 20 kV gana en el 64 %; no es una acción del replay | `robustez_n1` (aritmética) | E |
| 25 | Regla N1 + abstenerse sin dos modos, solo vista barata (136 pares) | acepta 100 de 136; MAE 7,49; erróneas 41/100 (41/136). Las 55 reservas de las 277 imágenes fallan todas (> 5 pp): la media de entrenamiento no podía acertar; abstenerse conserva los 59 aciertos baratos, no demuestra que la bandera reconozca errores de segmentación | `robustez_n1` (aritmética) | E |
| 26 | Variación espacial | dentro de un mismo cuadro la verdad varía entre teselas de 512 px en mediana 32,2 pp (máx. 83,6): más que la tolerancia de 5 pp y que todo lo que compra el dwell | `e2_teselas.csv` | E |
| 27 | B (método entregado) frente a N1 en las 114 teselas nunca vistas (protocolo escrito antes, una ejecución) | MAE B 15,31 vs N1 7,79 vs media de entrenamiento 17,84 (AsCast 16,17/12,37/18,31 · Q980_0h 17,22/7,64/19,14 · Q980_9h 12,54/3,35/16,07); N1 mejor en las 3 muestras y en los 11 campos; B ≈ cerca de la media | `campana_final/e2_b_vs_n1.csv`, `b_vs_n1_teselas.py` | E |
## Frases vetadas (buscar con grep antes de congelar)
«autonomy achieved», «uncertainty-aware», «adaptive acquisition», «N1 warns when it cannot measure», «N1 validated/generalizes», «level bias» / «sesgo de nivel» (para I2), «all signals preregistered», «more than 45 preregistered signals failed», «277 images of each specimen», «mean error… 10.7», «25×» sin matiz, «the learned model does not transfer» (decir: transfiere débilmente), «choosing the estimator gives more» (decir: oracle headroom).
## El sistema entregado
`fraction` = B (bosque, vista barata, 11,82 en la prueba apartada); `accept` = siempre True; `risk` = ambigüedad del bosque, **sin validar como confianza**; N1 = hallazgo exploratorio, no el método entregado. La política de 3 decisiones es experimental.
