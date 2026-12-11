---
marp: true
theme: default
paginate: true
style: |
  @import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&family=Montserrat:ital,wght@0,600;0,700&display=swap');

  section {
    font-family: 'Source Sans 3', sans-serif;
    color: #272857;
  }
  h1, h2, h3 {
    font-family: 'Montserrat', sans-serif;
    font-weight: 700;
    color: #292459;
  }
  h2 { color: #00617d; }
  strong { color: #00617d; }
  em { color: #565ca5; font-style: italic; }
  a { color: #00617d; }
  table thead th {
    background: #292459;
    color: #ffffff;
    font-family: 'Montserrat', sans-serif;
  }
  table td, table th { border-color: #d9dce8; }
  hr { border: none; border-top: 3px solid #fdcc43; }
  blockquote {
    border-left: 4px solid #fdcc43;
    margin-left: 0;
    padding-left: 20px;
    color: #565ca5;
  }
  pre {
    background: #f4f5fa;
    border-radius: 8px;
  }

  section::before {
    content: '';
    position: absolute;
    left: 36px;
    bottom: 20px;
    width: 92px;
    height: 26px;
    background-image: url('assets/main-es-color.svg');
    background-repeat: no-repeat;
    background-size: contain;
    opacity: 0.9;
  }

  section.title {
    background: linear-gradient(135deg, #292459 0%, #00617d 100%);
    color: #ffffff;
    justify-content: center;
  }
  section.title h1, section.title h2 { color: #ffffff; }
  section.title::before {
    width: 190px;
    height: 50px;
    left: 70px;
    bottom: 50px;
    background-image: url('assets/main-es-wh.svg');
    opacity: 1;
  }
  section.title::after { content: none; }
---


<!-- _class: title -->
<!-- _paginate: false -->

# N4 — API con FastAPI
## arquitectura hexagonal e IA asistida

Sesión 4 de 5 · 4 horas

---

# Hoy dejamos el script atrás

De un único fichero con todo mezclado (N2/N3)...

...a tres capas que no se conocen entre sí más de lo imprescindible, expuestas
como una **API** real.

---

# El problema que resuelve

En N2/N3, validar, decidir y ejecutar estaban todo mezclado en el mismo
fichero.

Si mañana cambia **de dónde** vienen los datos o **cómo** se exponen, hay que
tocar el mismo sitio una y otra vez.

---

# Dominio: el puerto

Las reglas puras del negocio, sin saber nada de Pydantic, FastAPI ni
ficheros.

`ValidadorPort`: "algo que sabe validar una lectura y decir por qué no es
válida, si no lo es" — sin decir **cómo**.

---

# Aplicación: el caso de uso

`ValidarLectura` es el "cerebro" que orquesta — pero no sabe cómo se valida
de verdad, solo que **hay alguien (el puerto) que lo sabe**.

---

# Infraestructura: el adaptador

`ValidadorPydantic`: la misma lógica de validación de N2 (el modelo Pydantic
+ el chequeo manual de NaN), ahora **detrás de un contrato**.

Mañana se puede cambiar de adaptador sin tocar el caso de uso.

---

# 🎥 Demo en vivo

*(sin diapositiva — seguir `guion.md`, bloque 2: construir las tres capas +
el adaptador de juguete)*

---

# 🛠️ Ejercicio 1 — Montar la API

Ver `ejercicios/enunciados/01-montar-la-api.md`

`GET /health` y `POST /validar`, sobre las tres capas que acabáis de ver en
la demo.

---

# IA asistida sin romper la arquitectura

Un asistente de IA tiende a meter la validación **directamente en la ruta**
de FastAPI — hay que devolver esa lógica al adaptador.

Si el asistente toca `domain/ports.py` para algo muy específico de pandas o
HTTP, es una señal de alarma.

---

# 🛠️ Ejercicio 2 — Endpoint `/resumen`

Ver `ejercicios/enunciados/02-endpoint-resumen.md`

La misma agregación por ciclo de N2/N3, ahora como caso de uso detrás de un
endpoint.

---

# 🛠️ Ejercicio 3 — Tests y PR

Ver `ejercicios/enunciados/03-tests-y-pr.md`

Esta es la evidencia de la sesión: tests con `TestClient` para los 3
endpoints, en un PR.

---

# Cierre

- Cada pareja enseña, 30 segundos, una petición real a su API
- Dudas
- **N5**: vais a registrar y desplegar un modelo de verdad con MLflow — y se
  va a servir a través de la API de hoy

