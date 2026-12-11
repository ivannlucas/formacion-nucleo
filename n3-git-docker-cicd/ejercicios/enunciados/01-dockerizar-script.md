# Ejercicio 1 — Dockerizar vuestro script (30 min, dificultad baja)

## Punto de partida

Vuestro `procesar_lecturas.py` del ejercicio 3 de N2 (con el linter en verde), y el CSV de datos
en [`../base/lecturas_sensores.csv`](../base/lecturas_sensores.csv). Si no terminasteis el
ejercicio 3 de N2, pedid al formador una copia de referencia del script — no os bloquea por no
haber acabado N2.

## Objetivo

Construir vosotros mismos la imagen Docker que ejecuta vuestro script, igual que hizo Enrique en
la demo — no usar una ya hecha, como en N1, sino escribir el `Dockerfile`.

## Pasos

1. En la misma carpeta que vuestro script y el CSV, creá un fichero `requirements.txt`:

   ```
   pandas
   pydantic
   ```

2. Creá un `Dockerfile` (sin extensión, el nombre es literal `Dockerfile`):

   ```dockerfile
   FROM python:3.11-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY procesar_lecturas.py lecturas_sensores.csv ./
   CMD ["python", "procesar_lecturas.py"]
   ```

   Si vuestro script o vuestro CSV se llaman distinto, ajustad los nombres en el `COPY` y en
   vuestro propio código (el `main()` debe leer el CSV por su nombre de fichero, no por una ruta
   absoluta de vuestro ordenador).

3. Construid la imagen:

   ```bash
   docker build -t procesar-lecturas .
   ```

4. Ejecutad un contenedor desde esa imagen:

   ```bash
   docker run procesar-lecturas
   ```

## Cómo sabéis que habéis terminado

La salida del `docker run` es idéntica a la que os daba el script ejecutándolo en local
directamente con `python3 procesar_lecturas.py` — mismo número de filas válidas/inválidas, mismo
resumen por ciclo.

## Si os atascáis

- ¿El `docker build` ha terminado sin errores de verdad, o se ha quedado a medias? Mirad el
  final de la salida en la terminal.
- ¿Los nombres de fichero en el `COPY` coinciden exactamente con los vuestros (mayúsculas
  incluidas)?
- Si `docker build` falla instalando `pandas`, probad de nuevo — a veces es un problema de red
  puntual, no del `Dockerfile`.
