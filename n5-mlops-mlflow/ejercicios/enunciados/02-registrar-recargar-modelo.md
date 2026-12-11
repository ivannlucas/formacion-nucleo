# Ejercicio 2 — Registrar el modelo y recargarlo por versión (40 min, dificultad media)

## Punto de partida

Vuestro `entrenar_modelo.py` del ejercicio 1, funcionando y trackeando runs en `mlflow ui`.

## Objetivo

Que entrenar deje de ser solo "un run más" y pase a ser "una versión nueva de un modelo con
nombre propio" — y comprobar que podéis recargar esa versión exacta, en otro script, y que
predice exactamente igual que en el momento de entrenar.

## Pasos

1. En `entrenar_modelo.py`, añadid `registered_model_name` a la llamada que ya teníais:

   ```python
   info = mlflow.sklearn.log_model(
       modelo,
       name="modelo",
       registered_model_name="prensa-vibracion",
   )
   ```

2. Ejecutad `entrenar_modelo.py` **dos veces**. La primera vez veréis en la terminal
   `Created version '1' of model 'prensa-vibracion'`; la segunda, `version '2'`. En `mlflow ui`,
   entrad en la pestaña "Models" (no en "Experiments") y comprobad que `prensa-vibracion` tiene
   ahora 2 versiones.

3. Creá un fichero nuevo, `recargar_modelo.py`:

   ```python
   import sys

   import mlflow

   from procesar_lecturas import cargar_y_validar
   from entrenar_modelo import construir_dataset

   NOMBRE_MODELO = "prensa-vibracion"


   def main():
       version = sys.argv[1] if len(sys.argv) > 1 else "1"
       validas, _ = cargar_y_validar("lecturas_sensores.csv")
       entradas, _ = construir_dataset(validas)

       modelo = mlflow.pyfunc.load_model(f"models:/{NOMBRE_MODELO}/{version}")
       predicciones = modelo.predict(entradas)
       print(f"Versión {version}: {list(predicciones)}")


   if __name__ == "__main__":
       main()
   ```

4. Ejecutad `python3 recargar_modelo.py 1` y `python3 recargar_modelo.py 2`, y comparad las dos
   listas de predicciones impresas.

## Cómo sabéis que habéis terminado

`recargar_modelo.py 1` y `recargar_modelo.py 2` imprimen las predicciones de cada versión, y
ambas coinciden con lo que habríais obtenido llamando a `.predict()` justo después de entrenar
cada una (en vuestro caso, al entrenar sobre el mismo CSV sin cambiar nada entre medias, las dos
listas deberían ser prácticamente idénticas — es un modelo determinista, no hay aleatoriedad de
por medio).

## Si os quedáis cortos de tiempo

Priorizad en este orden: que las dos versiones aparezcan registradas en `mlflow ui` > que
`recargar_modelo.py` cargue al menos una versión sin error > comparar las predicciones de las
dos a mano. Lo importante hoy es entender que **se pide por nombre y número de versión, nunca por
ruta de fichero** — si eso quedó claro, el resto se puede terminar en casa.
