# Ejercicio 1 — Validar lecturas de sensores (30 min, dificultad baja)

## Datos

[`../datos/lecturas_sensores.csv`](../datos/lecturas_sensores.csv) — 12 filas, 2 con errores a
propósito. Son datos inventados para el curso, pero con nombres y rangos inspirados en un caso
real del equipo — ver `../datos/README.md`.

## Objetivo

Escribir un modelo Pydantic (`Lectura`, como el de la demo) y un script que recorra el CSV fila a
fila, y para cada una diga si es válida o no — y si no lo es, por qué.

## Pasos

1. Creá un fichero `validar.py` con el modelo (es el mismo que ha usado el formador en la demo —
   copiadlo tal cual, lo importante hoy es el bucle de validación, no memorizar la sintaxis
   exacta de Pydantic):

   ```python
   from pydantic import BaseModel

   class Lectura(BaseModel):
       cycle_id: str
       t: float
       ps1: float
       ts1: float
       vs1: float
   ```

2. Cargad el CSV **con `dtype=str`**: `pd.read_csv(ruta, dtype=str)` — recordad el porqué de la
   demo (si no, preguntad).
3. Recorred las filas con un bucle `for` (sí, aquí sí usamos un bucle — es para ver la validación
   fila a fila; en el ejercicio 2 veréis por qué normalmente no hace falta).
4. Para cada fila, intentad crear un `Lectura(**fila.to_dict())` dentro de un `try`/`except
   ValidationError`. Si falla aquí, ya sabéis que esa fila no es válida (motivo: "no es un
   número válido").
5. Si la creación no ha fallado, hay un segundo paso: comprobad con `math.isnan(...)` si alguno
   de los 3 sensores (`ps1`, `ts1`, `vs1`) es `NaN`. Si lo es, la fila tampoco es válida (motivo:
   "falta un valor"), **aunque Pydantic no haya dado ningún error** — es justo el gotcha que
   habéis visto en la demo.
6. Al final, imprimid un resumen: cuántas filas válidas y cuántas no.

## Cómo sabéis que habéis terminado

Vuestro script detecta exactamente 2 filas inválidas de las 12:

```
Fila 2 inválida: no es un número válido (ps1='error_sensor')
Fila 5 inválida: falta un valor (ts1 es NaN)
Total: 10 válidas, 2 inválidas
```

(el índice de fila puede variaros según contéis desde 0 o desde 1 — lo importante es que sean
esas 2 filas y no otras, y que el total salga 10/2)

## Si os sale solo 1 fila inválida en vez de 2

Es la señal de que os habéis saltado el paso 5 (la comprobación de `math.isnan` después de
construir el objeto) — Pydantic por sí solo no rechaza el `NaN`, por diseño: es un gotcha, no un
bug vuestro.
