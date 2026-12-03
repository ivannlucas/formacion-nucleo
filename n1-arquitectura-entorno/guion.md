# N1 — Arquitectura de los sistemas del equipo y entorno de desarrollo

**Duración:** 4 h · **Formador:** Iván · **Evidencia:** entorno de desarrollo funcionando +
diagrama propio de la arquitectura

**Punto de partida asumido: CERO.** No se da por sabido qué es una terminal, qué es un repo, qué
es una API, ni que se sepa teclear un comando. Todo eso se explica aquí, no antes.

---

## 0. Bienvenida y "para qué sirve esto" (15 min) — teoría

Objetivo: que entiendan en qué consiste el trabajo del equipo ANTES de tocar nada técnico.

Guion hablado (adaptar al grupo):

> "El equipo construye programas que, a partir de datos de sensores o de documentos, predicen
> cosas útiles para empresas del sector agroalimentario — por ejemplo, si una máquina va a
> fallar antes de que falle de verdad. Hoy no vais a programar nada de eso todavía. Hoy vais a
> entender cómo está organizado el trabajo del equipo, y vais a dejar vuestro ordenador listo
> para poder programar a partir de mañana."

No usar las palabras "API", "repo", "contenedor", "arquitectura hexagonal" todavía. Se
introducen una a una en los bloques siguientes, con su "para qué" antes que su nombre.

---

## 1. Teoría — conceptos base con analogías (20 min)

Explicar, en este orden, usando la analogía de un restaurante en todo momento:

1. **Terminal**: "Es una ventana donde en vez de hacer clic, escribes lo que quieres que haga el
   ordenador, como línea de texto, y pulsas Enter. Es más lento de aprender pero mucho más
   potente que hacer clics, y es como habla el equipo con los ordenadores donde corre
   nuestro software." Mostrar en pantalla cómo se abre en su sistema operativo concreto.
2. **Carpeta / fichero** (repaso rápido, por si acaso): ya lo conocen del explorador de
   archivos, solo conectar con que en la terminal se ven igual pero escritos.
3. **Repositorio (repo)**: "Es una carpeta de proyecto, pero con memoria: guarda todo el
   historial de cambios y permite que varias personas trabajen a la vez sin pisarse. Hoy solo
   la vais a usar para traeros una copia a vuestro ordenador; cómo se guardan cambios lo vemos
   en N3."
4. **Servicio / API**: analogía del restaurante — "La cocina (el servicio) sabe cocinar, pero no
   habla directamente con el cliente. Hay una carta (la API) con los platos que puedes pedir, y
   un camarero (la petición HTTP) que lleva tu pedido a la cocina y te trae la respuesta.
   Nuestros modelos de IA son la cocina; la API es cómo cualquier otro programa les pide una
   predicción."
5. **Contenedor (Docker)**: "Es una caja que lleva dentro todo lo necesario para que un programa
   funcione igual en tu ordenador que en el servidor de producción — como si la cocina viajara
   entera con sus fogones, para que no dependa de la cocina que ya hubiera en el sitio donde
   la montas."

---

## 2. Demo en vivo (20 min)

El formador, compartiendo pantalla, hace una petición real a un endpoint ya desplegado de un
modelo de ejemplo (sustituir por el modelo de juguete del repo plantilla — ver
`material/`):

```bash
curl http://localhost:8000/models/<modelo-de-juguete>/health
curl -X POST http://localhost:8000/models/<modelo-de-juguete>/predict \
  -H "Content-Type: application/json" -d '{"...": "..."}'
```

Mientras ocurre, va dibujando en la pizarra/pantalla compartida, en tiempo real, las cajas:
`Terminal (cliente) → API → Servicio → Modelo → respuesta`, señalando en los logs del servidor
el momento exacto en que llega la petición.

Cierre del bloque: "Este dibujo que acabo de hacer es un diagrama de arquitectura. Es lo que vais
a construir vosotros mismos más tarde, sobre un caso ligeramente distinto."

---

## 3. Teoría — arquitectura hexagonal, en 4 ideas (15 min)

Explicar SIN nombrar "hexagonal" al principio:

1. El "cerebro" del programa (la lógica de negocio) no sabe de dónde vienen los datos ni a
   dónde van.
2. Para hablar con el exterior (una base de datos, una API, un fichero) usa "enchufes"
   (puertos) con una forma fija.
3. Puedes cambiar lo que hay detrás de un enchufe (p. ej. pasar de guardar en local a guardar en
   la nube) sin tocar el cerebro.
4. Esto se llama arquitectura hexagonal, y es la que usa `models-integrations-itacly` (u otro
   repo real del equipo) — mostrar 1 minuto la estructura de carpetas real
   (`app/domain`, `app/application`, `app/infrastructure`, `app/plugins/`) señalando qué
   carpeta es cada "enchufe".

---

## 4. Ejercicio 1 — preparar el entorno (30 min) · dificultad: baja

Ver enunciado: [`ejercicios/enunciados/01-preparar-entorno.md`](ejercicios/enunciados/01-preparar-entorno.md)

En parejas. Quien termine antes ayuda a quien se atasca. El formador circula resolviendo
bloqueos, no da la solución entera de golpe.

---

## ☕ Descanso (20 min)

Único descanso de la sesión, a mitad de las 4h. Avisar de antemano que es el único, para que no
se alarguen esperando otro más adelante.

---

## 5. Ejercicio 2 — levantar el repo plantilla y conseguir una respuesta (40 min) · dificultad: media

Ver enunciado: [`ejercicios/enunciados/02-levantar-repo.md`](ejercicios/enunciados/02-levantar-repo.md)

Primera "victoria rápida": ver con sus propios ojos una respuesta JSON en su terminal, generada
por un modelo corriendo en su propio ordenador.

---

## 6. Ejercicio 3 — dibujar su propio diagrama (30 min) · dificultad: alta (es la evidencia)

Ver enunciado: [`ejercicios/enunciados/03-diagrama-arquitectura.md`](ejercicios/enunciados/03-diagrama-arquitectura.md).
Notas de corrección para el formador (qué buscar en el diagrama): repo `formacion-nucleo-soluciones`.

A partir de lo visto en la demo y en el repo plantilla que acaban de levantar, completan una
plantilla de diagrama con cajas en blanco. No se trata de que memoricen nombres, sino de que
puedan explicar con sus palabras qué hace cada caja.

---

## 7. Cierre (10 min)

- Puesta en común: 2-3 personas enseñan su diagrama y lo explican en voz alta (30 segundos cada
  una).
- Resolver dudas sueltas.
- Qué toca en N2: "la próxima sesión vais a escribir vuestro primer código Python de verdad,
  para validar datos como los que acabáis de ver pasar por la API de hoy."

---

## Checklist de evidencia de la sesión

- [ ] Entorno instalado y verificado (checklist previo completo + verificación en vivo)
- [ ] Repo plantilla levantado y respondiendo a una petición real
- [ ] Diagrama propio completado y explicado en voz alta
