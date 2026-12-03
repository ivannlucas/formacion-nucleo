# Ejercicio 2 — Agregación con pandas (40 min, dificultad media)

## Punto de partida

Las filas válidas que habéis obtenido en el ejercicio 1 (podéis volver a cargarlas filtrando el
CSV, o guardar las válidas en un CSV intermedio en el ejercicio 1 — como prefiráis).

## Objetivo

Calcular, **sin usar ningún bucle `for`**, la media de `ps1`, `ts1` y `vs1` agrupada por
`cycle_id` (es decir: la media de cada sensor, por cada ciclo de prensado), y guardarla en un
nuevo CSV.

## Pasos

1. Cargad las lecturas válidas en un DataFrame de pandas.
2. Usad `groupby("cycle_id")` sobre las columnas `["ps1", "ts1", "vs1"]` para calcular la media
   por ciclo.
3. Guardad el resultado en `resumen_por_ciclo.csv`, con columnas: `cycle_id`, `ps1`, `ts1`, `vs1`.
4. Comprobad a ojo, con los datos de ejemplo, que el resultado tiene sentido (p. ej. `C1` debería
   salir con `ps1` alrededor de 160, `C3` con `ps1` alrededor de 168 — `C3` es el ciclo con más
   presión de los tres).

## Cómo sabéis que habéis terminado

Existe `resumen_por_ciclo.csv` con una fila por cada `cycle_id` distinto que aparecía en los datos
válidos (deberían ser 3: `C1`, `C2`, `C3`), y ninguna fila usa un bucle `for` explícito en vuestro
código para calcularla.

## Si os atascáis

`groupby` por sí solo no calcula nada — hay que encadenarle una operación, por ejemplo
`.mean()`. Si no sale, preguntad qué significa encadenar `.groupby(...).mean()` antes de seguir
probando a ciegas.
