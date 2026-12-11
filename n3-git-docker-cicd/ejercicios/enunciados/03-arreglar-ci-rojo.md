# Ejercicio 3 — Provocar un fallo, arreglarlo, PR en verde (40 min, dificultad alta — es la evidencia de la sesión)

## Objetivo

Ver el check de CI en **rojo** de verdad, entender por qué, arreglarlo, y terminar con un PR
abierto hacia `formacion-nucleo` cuyo check está en **verde**.

## Pasos

1. En una rama nueva de vuestro fork, rompé algo a propósito en vuestro
   `procesar_lecturas.py` — elegid solo UNA de estas opciones:

   - Un error de estilo que el linter detecte (p. ej. una línea de más de 100 caracteres, o una
     variable sin usar).
   - Un error real que rompa un test (p. ej. cambiar `math.isnan` por una comparación que no
     detecte el `NaN`, de forma que el test de N2 que comprobaba "2 inválidas" falle).

2. Haced commit y `git push` a vuestro fork.

3. Id a la pestaña `Actions` y mirad el job fallido. **Leed el log del paso que ha fallado antes
   de tocar nada** — el mensaje suele decir exactamente qué línea y qué regla ha roto.

4. Abrid un PR desde vuestra rama hacia `formacion-nucleo` (igual que en N1/N2). Comprobad que el
   PR muestra el check en rojo, con un enlace al log.

5. Corregid el problema en vuestro código, commit, `push` otra vez a la misma rama — el PR ya
   abierto se actualiza solo y vuelve a lanzar el workflow.

6. Esperad a que el check cambie a verde en el PR.

## Cómo sabéis que habéis terminado

Vuestro PR en `formacion-nucleo` muestra el check de CI en **verde**, y en el historial de la
rama se ve al menos una ejecución anterior en rojo — la evidencia de hoy no es "nunca falló",
es "falló, lo leí, lo arreglé".

## Si os quedáis cortos de tiempo

Priorizad en este orden: que el check llegue a estar en rojo de verdad (aunque sea al final de
la sesión) > que lo arregléis vosotros mismos > que llegue a verde dentro del horario de la
sesión. Si no os da tiempo a verlo en verde hoy, dejadlo tal cual y avisad al formador — seguir
viéndolo en casa forma parte del aprendizaje, no hay prisa artificial.
