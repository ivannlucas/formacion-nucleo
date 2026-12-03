# Ejercicio 3 — Script completo + PR (40 min, dificultad alta — es la evidencia de la sesión)

## Objetivo

Juntar el ejercicio 1 y el ejercicio 2 en un único script limpio, que pase el linter del equipo
en verde, tenga un par de tests, y entregarlo como PR desde vuestro fork.

## Pasos

1. Juntad la validación (ejercicio 1) y la agregación (ejercicio 2) en un único fichero
   `procesar_lecturas.py`, con al menos dos funciones (no todo en un bloque de código suelto),
   por ejemplo `cargar_y_validar(ruta_csv)` y `agregar_por_ciclo(lecturas_validas)`.
2. Ejecutad el linter y corregid lo que marque, hasta estar en verde:

   ```bash
   flake8 procesar_lecturas.py
   pylint procesar_lecturas.py
   ```

   No vale "silenciar" el aviso con un comentario `# noqa` o `# pylint: disable` salvo que no
   encontréis de verdad cómo arreglarlo — en ese caso, preguntad antes de desactivarlo.

3. Escribid 2-3 tests con `pytest` para `cargar_y_validar` (por ejemplo: que una fila buena pasa,
   que una fila con un sensor no numérico se descarta, que `lecturas_sensores.csv` da el número
   de válidas/inválidas esperado — 10/2).
4. Haced commit de vuestro script y tests en vuestra carpeta personal dentro de
   `n2-python-datos/ejercicios/entregas/<vuestro-nombre>/`, y abrid un PR desde vuestro fork
   hacia este repo (mismo mecanismo que en N1).

## Cómo sabéis que habéis terminado

- `flake8` y `pylint` no dan ningún error sobre vuestro fichero
- `pytest` pasa en verde
- El PR está abierto y visible en GitHub

## Si os quedáis cortos de tiempo

Priorizad en este orden: que el script funcione > que el linter esté en verde > los tests. Un
script funcional con el linter en rojo es mejor evidencia de dónde estáis que un script a medias
— avisad al formador de qué habéis dejado sin terminar en el PR.
