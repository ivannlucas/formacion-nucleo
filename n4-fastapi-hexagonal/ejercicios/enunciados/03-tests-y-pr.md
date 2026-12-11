# Ejercicio 3 — Tests con `TestClient` y PR (45 min, dificultad alta — es la evidencia de la sesión)

## Objetivo

Escribir tests de verdad para los 3 endpoints (no solo probarlos a mano con `curl` o `/docs`), y
terminar con un PR hacia `formacion-nucleo` con esos tests en verde — esa es la evidencia de hoy.

## Pasos

1. Creá `test_api.py` junto a `domain/`, `application/` e `infrastructure/`, usando
   `fastapi.testclient.TestClient` para llamar a vuestra propia app sin tener que arrancar
   `uvicorn`:

   ```python
   from fastapi.testclient import TestClient
   from infrastructure.api import app

   client = TestClient(app)

   def test_health():
       r = client.get("/health")
       assert r.status_code == 200
       assert r.json() == {"status": "ok"}
   ```

2. Añadid un test para `/validar` con una lectura correcta, y **dos** tests para los dos tipos de
   lectura incorrecta que ya conocéis de N2: un valor no numérico (p. ej. `ps1: "error_sensor"`)
   y un NaN (enviad `ts1: "nan"` como texto — Pydantic lo convierte a número y vuestro adaptador
   lo detecta igual que detectaba la celda vacía del CSV).

3. Añadid un test para `/resumen` que compruebe que aparecen los 3 ciclos (`C1`, `C2`, `C3`) con
   las medias ya conocidas.

4. Ejecutad vuestros tests:

   ```bash
   python3 -m pytest
   ```

5. Haced commit de todo lo de hoy (`domain/`, `application/`, `infrastructure/`, `test_api.py`) en
   una rama nueva de vuestro fork, y abrid un PR hacia `formacion-nucleo`, igual que en sesiones
   anteriores.

## Cómo sabéis que habéis terminado

Vuestro PR muestra `pytest` en verde con, como mínimo, los 5 tests: `/health`, `/validar` válido,
`/validar` con texto no numérico, `/validar` con NaN, y `/resumen`.

## Si os quedáis cortos de tiempo

Priorizad en este orden: que los tests de `/validar` (los tres casos) estén escritos y en verde
> que esté el de `/resumen` > que llegue a abrirse el PR dentro del horario de la sesión. Abrir el
PR fuera de horario, en casa, también cuenta como evidencia — avisad al formador si os pasa.
