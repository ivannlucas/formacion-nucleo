# Ejercicio 1 — Trackear vuestro primer entrenamiento con MLflow (30 min, dificultad baja)

## Punto de partida

Vuestro `procesar_lecturas.py` de N2/N3 (con `cargar_y_validar` funcionando), y el CSV de datos
en [`../base/lecturas_sensores.csv`](../base/lecturas_sensores.csv). Si no lo tenéis, pedid al
formador una copia de referencia — no os bloquea por no haber acabado N2/N3.

## Objetivo

Entrenar un modelo sencillo que prediga la vibración (`vs1`) a partir de la presión y la
temperatura (`ps1`, `ts1`) de cada lectura, y que ese entrenamiento quede **trackeado** con
MLflow — parámetros, métrica y el modelo en sí — para poder revisarlo después en `mlflow ui`, en
vez de solo verlo pasar por la terminal.

## Pasos

1. En la misma carpeta que vuestro script y el CSV, creá `entrenar_modelo.py`:

   ```python
   import mlflow
   import mlflow.sklearn
   from sklearn.linear_model import LinearRegression
   from sklearn.metrics import mean_absolute_error

   from procesar_lecturas import cargar_y_validar


   def construir_dataset(lecturas_validas):
       entradas = [[lectura.ps1, lectura.ts1] for lectura in lecturas_validas]
       objetivo = [lectura.vs1 for lectura in lecturas_validas]
       return entradas, objetivo


   def main():
       validas, _ = cargar_y_validar("lecturas_sensores.csv")
       entradas, objetivo = construir_dataset(validas)

       with mlflow.start_run():
           modelo = LinearRegression()
           modelo.fit(entradas, objetivo)
           mae = mean_absolute_error(objetivo, modelo.predict(entradas))

           mlflow.log_param("n_muestras", len(entradas))
           mlflow.log_metric("mae_entrenamiento", mae)
           info = mlflow.sklearn.log_model(modelo, name="modelo")

       print(f"Run: {info.run_id}")


   if __name__ == "__main__":
       main()
   ```

2. Ejecutadlo:

   ```bash
   python3 entrenar_modelo.py
   ```

3. En otra terminal, en la misma carpeta, lanzad la interfaz de MLflow:

   ```bash
   mlflow ui
   ```

   Abrid `http://127.0.0.1:5000` en el navegador.

4. Entrad en el run que acabáis de crear — comprobad que aparecen el parámetro `n_muestras`, la
   métrica `mae_entrenamiento` y, en la pestaña "Artifacts", el modelo guardado.

5. Ejecutad `entrenar_modelo.py` una segunda vez y refrescad `mlflow ui` — debería aparecer un
   **segundo** run, sin que el primero desaparezca ni se sobrescriba.

## Cómo sabéis que habéis terminado

`mlflow ui` muestra, en la misma carpeta de trabajo, al menos dos runs distintos de vuestro
entrenamiento, cada uno con su parámetro `n_muestras` y su métrica `mae_entrenamiento` visibles.

## Si os atascáis

- ¿Ejecutasteis `mlflow ui` desde la misma carpeta en la que ejecutasteis `entrenar_modelo.py`?
  MLflow guarda los runs en la carpeta desde la que se lanza el script — si cambiáis de carpeta,
  parece que "no hay nada".
- Si `mlflow ui` no abre en el navegador, mirad en la terminal qué puerto ha usado realmente
  (a veces no es el 5000 si ya estaba ocupado) y usad `mlflow ui --port <otro>`.
- ¿El CSV está en la misma carpeta que el script, con ese nombre exacto?
