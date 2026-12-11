# Ejercicio 2 — Endpoint `/resumen` (40 min, dificultad media)

## Punto de partida

Vuestro `infrastructure/api.py` del ejercicio 1, con `/health` y `/validar` ya funcionando.

## Objetivo

Añadir `GET /resumen`: lee el CSV de lecturas, descarta las filas inválidas (reutilizando el
mismo caso de uso `ValidarLectura` del ejercicio 1) y devuelve la media de `ps1`, `ts1` y `vs1`
agrupada por `cycle_id` — la misma agregación que ya construisteis en N2 y volvisteis a ver
corriendo dentro de un contenedor en N3.

## Pasos

1. Creá `application/resumen_ciclos.py` — un caso de uso nuevo de aplicación, que no sabe nada de
   ficheros ni de HTTP, solo de agregar filas ya validadas:

   ```python
   import pandas as pd

   def agregar_por_ciclo(filas_validas: list[dict]) -> pd.DataFrame:
       df = pd.DataFrame(filas_validas)
       return df.groupby("cycle_id")[["ps1", "ts1", "vs1"]].mean().reset_index()
   ```

2. En `infrastructure/api.py`, añadid el endpoint que lee el CSV, filtra con el caso de uso de
   validación, y agrega con el caso de uso que acabáis de crear:

   ```python
   from pathlib import Path
   import pandas as pd
   from application.resumen_ciclos import agregar_por_ciclo

   CSV_PATH = Path(__file__).parent / "lecturas_sensores.csv"

   @app.get("/resumen")
   def resumen() -> list[dict]:
       df = pd.read_csv(CSV_PATH, dtype=str)
       filas_validas = []
       for fila in df.to_dict(orient="records"):
           es_valida, _ = validar_lectura.ejecutar(fila)
           if es_valida:
               filas_validas.append({
                   "cycle_id": fila["cycle_id"],
                   "ps1": float(fila["ps1"]),
                   "ts1": float(fila["ts1"]),
                   "vs1": float(fila["vs1"]),
               })
       return agregar_por_ciclo(filas_validas).to_dict(orient="records")
   ```

   Ojo con `pd.read_csv(..., dtype=str)`: si se quita el `dtype=str`, pandas convierte él solo
   las columnas numéricas y la celda vacía del NaN (y el texto `error_sensor`) pueden comportarse
   de forma distinta a lo que espera el validador — el mismo gotcha que ya visteis en N2, ahora
   dentro de la API.

## Cómo sabéis que habéis terminado

`GET /resumen` devuelve exactamente 3 filas (`C1`, `C2`, `C3`), con las mismas medias que ya
visteis en N2 y N3 (`C1`: `ps1` ≈ 160.33, `C2`: `ps1` ≈ 155.3, `C3`: `ps1` ≈ 168.35).

## Si os atascáis

- Si `/resumen` da un error 500, mirad la terminal donde corre `uvicorn` — el traceback real
  aparece ahí, no en el navegador.
- Si las medias no coinciden con las de N2/N3, comprobad que `dtype=str` está puesto en el
  `pd.read_csv` y que la conversión a `float` solo se hace **después** de que el validador haya
  dicho que la fila es válida.
