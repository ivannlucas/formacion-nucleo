# Ejercicio 3 — Desplegar el modelo detrás de una API (40 min, dificultad alta — es la evidencia de la sesión)

## Objetivo

Que vuestro modelo registrado deje de ser algo que solo se recarga desde un script de consola y
pase a estar **desplegado**: una API en marcha a la que cualquiera puede pedirle una predicción
por HTTP, sin saber nada de MLflow ni de Python por detrás.

Hoy la API es deliberadamente mínima — una sola ruta, sin arquitectura hexagonal (eso ya lo
vimos en N4). El foco de hoy es el modelo, no la API.

## Pasos

1. Creá `servir_modelo.py`, completando los huecos marcados con `# TODO`:

   ```python
   import os

   import mlflow
   from fastapi import FastAPI
   from pydantic import BaseModel

   NOMBRE_MODELO = "prensa-vibracion"
   VERSION = os.environ.get("MODEL_VERSION", "1")

   app = FastAPI(title="prensa-vibracion")
   # TODO: cargad el modelo registrado (NOMBRE_MODELO, VERSION) con mlflow.pyfunc.load_model,
   # igual que en recargar_modelo.py del ejercicio 2 — pero aquí fuera de cualquier función,
   # para que se cargue UNA vez, al arrancar la API, no en cada petición.


   class LecturaEntrada(BaseModel):
       ps1: float
       ts1: float


   @app.post("/predecir")
   def predecir(lectura: LecturaEntrada):
       # TODO: llamad a modelo.predict(...) con [[lectura.ps1, lectura.ts1]] y devolved un dict
       # con al menos "version_modelo" y la predicción (convertida a float, no a np.float64 —
       # FastAPI no sabe serializar tipos de numpy).
       pass
   ```

2. Arrancad la API:

   ```bash
   uvicorn servir_modelo:app --port 8000
   ```

3. En otra terminal, pedidle una predicción:

   ```bash
   curl -X POST http://127.0.0.1:8000/predecir \
     -H "Content-Type: application/json" \
     -d '{"ps1": 160.0, "ts1": 36.2}'
   ```

4. (Opcional, si os sobra tiempo) Probad el "rollback" del que habló el formador: parad la API,
   arrancadla de nuevo con `MODEL_VERSION=2 uvicorn servir_modelo:app --port 8000`, y repetid el
   mismo `curl` — comparad la respuesta con la del paso 3, sin haber reentrenado nada.

## Cómo sabéis que habéis terminado

El `curl` del paso 3 responde con un JSON real (no un error) que incluye la versión del modelo
servida y un número de predicción con sentido (en el rango de las vibraciones del CSV, aprox.
0.54-0.61).

## Rúbrica de evidencia de la sesión

Completad esto con vuestros datos reales (no copiéis el ejemplo) y guardadlo donde os indique el
formador:

- [ ] Run ID del entrenamiento de la versión 1: `___________`
- [ ] Run ID del entrenamiento de la versión 2: `___________`
- [ ] Comando `curl` ejecutado de verdad (pegadlo tal cual salió en vuestra terminal):
  ```
  (pegar aquí vuestro curl + respuesta real)
  ```
- [ ] Versión del modelo que respondió: `___________`
- [ ] Una frase propia: si mañana esa versión tuviera un problema en producción, ¿qué comando
  cambiaríais para volver a la anterior, sin reentrenar nada?

## Si os quedáis cortos de tiempo

Priorizad en este orden: que la API arranque sin error > que el `curl` del paso 3 responda con
una predicción real > la rúbrica rellenada con datos reales > el paso 4 (opcional). Si no llegáis
al paso 4 hoy, no pasa nada — la idea del rollback ya quedó explicada en la teoría, probarlo en
casa cuenta igual.
