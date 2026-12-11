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

# N5 — MLOps con MLflow
## Registro y despliegue

Sesión 5 de 5 · 4 horas

---

# Hoy cerráis el itinerario

- En N3 dejamos una frase suelta: *"Git decide qué versión está desplegada
  en producción — en N5 lo veréis con modelos de IA"*
- Hoy respondéis a una pregunta: ¿cómo sabéis, con certeza, **qué versión**
  de vuestro modelo es esa, y cómo la recargáis igual dentro de 3 meses?

---

# ¿Qué es un run de MLflow?

Un **run** = una ejecución de entrenamiento, con un identificador único.

Igual que un **commit** captura "así estaba el código en este momento", un
run captura "así entrené este modelo en este momento".

---

# Parámetro vs. métrica

**Parámetro** (`log_param`): algo que decidisteis ANTES de entrenar (p. ej.
cuántas muestras usasteis). No cambia durante el entrenamiento.

**Métrica** (`log_metric`): un número que mide qué tal ha ido (p. ej. el
error). Se puede trackear varias veces en el mismo run.

---

# 🎥 Demo en vivo

*(sin diapositiva — seguir `guion.md`, bloque 2: entrenar en directo y
abrir `mlflow ui`)*

---

# Registrar un modelo: nombre + versión

Registrar = darle un **nombre estable** (p. ej. `prensa-vibracion`) que
numera versiones automáticamente (v1, v2, v3...) en cada entrenamiento.

El run es "este entrenamiento, con su id feo". La versión registrada es
"la entrada N del catálogo de modelos de producción".

---

# Recargar por nombre y versión, no por ruta

`models:/prensa-vibracion/2` carga siempre la versión 2 — la entrenase
quien la entrenase, esté donde esté el fichero real.

MLflow lleva la contabilidad; vosotros solo pedís nombre + número.

---

# 🛠️ Ejercicio 1 — Trackear vuestro entrenamiento

Ver `ejercicios/enunciados/01-trackear-entrenamiento.md`

---

# Por qué importa de verdad

Un equipo de IA real nunca sobrescribe el modelo en producción: publica
una **versión nueva al lado**, y solo cambia el puntero cuando está
verificada.

Si falla: **rollback** — volver a la versión anterior, sin reentrenar nada.

---

# 🛠️ Ejercicio 2 — Registrar y recargar el modelo

Ver `ejercicios/enunciados/02-registrar-recargar-modelo.md`

---

# 🛠️ Ejercicio 3 — Desplegar el modelo

Ver `ejercicios/enunciados/03-desplegar-modelo.md`

Esta es la evidencia de la sesión — incluye una rúbrica al final.

---

# Qué hace un equipo de IA real con esto

Lo que acabáis de montar en miniatura es, literalmente, lo que hace un
equipo en producción: entrenar nunca sobrescribe lo que ya sirve, y un
`/rollback` vuelve atrás sin reentrenar.

---

# Cierre

- Cada pareja enseña su `curl` con la versión del modelo servida
- Dudas
- **Fin del itinerario**: de "clonar y ejecutar un contenedor dado" a
  "entrenar, versionar y desplegar vuestro propio modelo"

