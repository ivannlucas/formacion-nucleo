# Ejercicio 2 — Levantar el repo plantilla y conseguir una respuesta (40 min, dificultad media)

> **Pendiente**: este ejercicio depende de un repo plantilla con un único "modelo de juguete"
> que arranque con `docker compose up` a la primera. Todavía no existe — hay que crearlo (ver
> nota en `material/`) antes de poder dar este ejercicio por cerrado. El enunciado de abajo es
> el objetivo final, no un borrador ya probado.

## Objetivo

Traeros una copia de un repo de ejemplo a vuestro ordenador, arrancarlo, y conseguir que os
responda una predicción — el mismo tipo de respuesta que ha visto Iván en la demo, pero
ejecutada por vosotros.

## Pasos

1. Cloná el repo plantilla:

   ```bash
   git clone <url-del-repo-plantilla>
   cd <carpeta-del-repo>
   ```

2. Levantadlo con Docker:

   ```bash
   docker compose up
   ```

   Esperad a ver un mensaje indicando que el servicio está arrancado (el formador aclara qué
   mensaje exacto buscar).

3. En otra terminal (dejad la anterior abierta, el servicio sigue corriendo ahí), comprobad que
   responde:

   ```bash
   curl http://localhost:8000/models/<modelo-de-juguete>/health
   ```

4. Haced una petición de predicción real:

   ```bash
   curl -X POST http://localhost:8000/models/<modelo-de-juguete>/predict \
     -H "Content-Type: application/json" -d '{"...": "..."}'
   ```

## Cómo sabéis que habéis terminado

Veis en vuestra terminal una respuesta en formato JSON con una predicción, no un error.

## Si os atascáis

- ¿El `docker compose up` ha terminado de arrancar del todo? (mirar los logs, no hay prisa)
- ¿Estáis usando la segunda terminal para el `curl`, dejando la primera con el servicio
  corriendo?
- Si lleváis más de 5 minutos atascados en el mismo punto, preguntad.
