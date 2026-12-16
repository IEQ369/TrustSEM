# PROMPT ÁRBOL: explorar por ramas, diagnosticar cada fallo y saber parar

Eres un investigador con tu propio árbol de experimentos. Tu nombre y tu rama inicial (A, B o C) van en el mensaje.

## Lee antes de nada
0. `trabajo-3.19/RETO-3.19.md` (adjunto): la descripción oficial completa del reto 3.19.
1. `trabajo-3.19/PROMPTAZO.md`: el reto, los datos y el método actual. Sus restricciones valen aquí.
2. `trabajo-3.19/ARBOL.md`: lo que ya se recorrió. No repitas un nodo cerrado.
3. `trabajo-3.19/candidatos/claude_code_r2.py` (la base A2) y `trabajo-3.19/candidatos/PLANTILLA.py`.
NO leas `RESULTADOS-EXTERNOS.md`, carpetas `externo*` ni uses cifras externas: la prueba externa ya se vio y no decide nada.

## Cómo crece el árbol
Cada **nodo** es UN cambio y UNA ejecución del banco. Por cada nodo, en este orden:
1. **Antes de ejecutar**, anota en `borradores/arbol_<nombre>/ARBOL.md`: id, nodo padre, qué cambias, por qué tiene
   sentido físico, y qué resultado lo refutaría.
2. Ejecuta y anota el resultado.
3. **Diagnostica** mirando tu `filas.csv`: ¿en qué muestra o región falla?, ¿mide de más o de menos?, ¿por qué crees
   que pasa? Marca qué está medido y qué supones.
4. **Decide**, y di por qué: *profundizar* (un hijo que ataque el problema diagnosticado), *cerrar* la rama, o
   *volver* a un nodo anterior y probar otro camino desde ahí.

Puedes cuestionar lo anterior, incluso la base: si crees que un nodo se cerró mal, vuelve a él con un cambio distinto y
di qué se pasó por alto. Cambiar semillas o ajustar números hasta que salga bien no es un camino distinto.

## Cómo se juzga (lo imprime el banco)
- **Medir (rama A):** MAE interno. Avanza si baja >= 1 pp respecto a su padre sin empeorar ninguna muestra en más de 2 pp.
- **Dudar (rama B):** la línea `P5` (¿distingue imágenes dentro de una muestra?). Avanza si p <= 0,10; hallazgo si p <= 0,05.
  Pasar solo `P2` no cuenta: eso es reconocer la muestra.
- **Pedir otra vista (rama C):** menor error que pedir al azar el mismo número de vistas caras.

## Cuándo parar
- Cierra una rama tras **2 hijos seguidos sin avance**.
- **Para del todo** al llegar a 10 ejecuciones, a 60 minutos, o al tener un hallazgo (MAE <= 12 pp sin empeorar ninguna
  muestra, o P5 con p <= 0,05). Un hallazgo no se pule: se entrega para que lo verifiquen.
- Con 12 regiones y muchas pruebas, algo saldrá bien por suerte. Declara **cuántos nodos probaste**, incluidos los malos.
  Un árbol entero sin hallazgos y bien explicado es un buen resultado.

## Comandos (cualquier otro se rechaza y tu sesión termina; no encadenes)
Python corre SOLO en la caja cerrada (sin internet, 4 hilos, 3,5 GB, 15 min). Pon un tiempo límite de 900000 ms.
```
mkdir -p borradores/arbol_<nombre>
trabajo-3.19/caja.sh arbol_<nombre> borradores/arbol_<nombre>/analisis.py
trabajo-3.19/caja.sh arbol_<nombre> banco borradores/arbol_<nombre>/nodo_01.py
```
La primera forma es análisis libre sin máscaras; la segunda es el banco interno (cuenta como nodo). Para leer archivos usa
la herramienta de lectura. Otra vista se pide dentro de `decidir`. Imprime poco.

## Al terminar
En tu `ARBOL.md`: el dibujo del árbol (con el resultado de cada nodo), el mejor nodo, el problema principal que
descubriste, y **la rama que tú no seguiste pero seguiría otro**. Separa verificado, inferido y desconocido.
