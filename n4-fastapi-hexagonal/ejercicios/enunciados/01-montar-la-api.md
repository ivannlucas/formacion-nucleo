# Ejercicio 1 — Montar la API: `/health` y `/validar` (40 min, dificultad baja)

## Punto de partida

Las tres capas de [`../base/`](../base/) (`domain/ports.py`, `application/validar_lectura.py`,
`infrastructure/validador_pydantic.py`) — las mismas que construyó el formador en la demo. Hoy no
se tocan, solo se usan.

## Objetivo

Exponer el caso de uso `ValidarLectura` como una API real con FastAPI, con dos endpoints:
`GET /health` y `POST /validar`.

## Pasos

1. Instalad lo que falte: `pip install -r ../base/requirements.txt`.

2. Creá `infrastructure/api.py`. Primero, la app y el caso de uso ya cableado con su adaptador:

   ```python
   from fastapi import FastAPI

   from application.validar_lectura import ValidarLectura
   from infrastructure.validador_pydantic import ValidadorPydantic

   app = FastAPI(title="API de lecturas de sensores")
   validar_lectura = ValidarLectura(ValidadorPydantic())
   ```

3. Añadid el endpoint de salud:

   ```python
   @app.get("/health")
   def health() -> dict:
       return {"status": "ok"}
   ```

4. Añadid el endpoint de validación. **Importante**: el modelo de entrada debe tener todos los
   campos como texto (`str`), no como número — igual que un CSV, el dato llega "en bruto" y es el
   adaptador quien decide si es un número válido o no:

   ```python
   from pydantic import BaseModel

   class LecturaInput(BaseModel):
       cycle_id: str
       t: str
       ps1: str
       ts1: str
       vs1: str

   @app.post("/validar")
   def validar(lectura: LecturaInput) -> dict:
       es_valida, motivo = validar_lectura.ejecutar(lectura.model_dump())
       return {"valida": es_valida, "motivo": motivo}
   ```

5. Arrancad la API y probadla:

   ```bash
   uvicorn infrastructure.api:app --reload
   ```

   Abrid `http://127.0.0.1:8000/docs` — FastAPI genera una documentación interactiva sola, probad
   `/health` y `/validar` desde ahí mismo (botón "Try it out").

## Cómo sabéis que habéis terminado

- `GET /health` devuelve `{"status": "ok"}`.
- `POST /validar` con una lectura correcta (p. ej. `ps1: "160.2"`) devuelve
  `{"valida": true, "motivo": null}`.
- `POST /validar` con `ps1: "error_sensor"` devuelve
  `{"valida": false, "motivo": "no es un número válido"}`.

## Si os atascáis

- Si `uvicorn` dice `ModuleNotFoundError`, comprobad que estáis ejecutándolo desde la carpeta que
  contiene `domain/`, `application/` e `infrastructure/` como subcarpetas (no desde dentro de
  `infrastructure/`).
- Si `POST /validar` os devuelve un 422 en vez de `{"valida": false, ...}`, revisad que
  `LecturaInput` tenga los campos como `str` y no como `float` — ese es precisamente el punto del
  ejercicio.
