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

# N3 — Git, Docker y CI/CD
## con GitHub Actions y GitOps

Sesión 3 de 5 · 4 horas

---

# Hoy cerramos dos huecos

- En N1 **usasteis** un contenedor ya hecho — hoy lo **construís** vosotros
- En N2 comprobabais el linter y los tests **a mano** — hoy lo hace una
  máquina, sola, en cada `push`

---

# Ramas y commits

**Rama (branch)**: una copia de trabajo paralela — tocar algo arriesgado no
rompe lo que ya funciona en `main`.

**Commit atómico**: debe explicarse en una frase ("arregla la validación del
NaN", no "cambios varios").

---

# Conflictos de fusión

Pasa cuando dos ramas tocan la **misma línea** de formas distintas, y Git no
sabe cuál querías.

No es un error vuestro ni de Git — hace falta un humano para decidir.

---

# 🎥 Demo en vivo

*(sin diapositiva — seguir `guion.md`, bloque 2: conflicto de fusión en vivo
+ construir el `Dockerfile`)*

---

# Imagen vs. contenedor

La **imagen** es la receta congelada (como una clase).

El **contenedor** es una instancia corriendo de esa receta (como un objeto)
— se puede arrancar el mismo contenedor muchas veces desde la misma imagen.

---

# El `Dockerfile`, instrucción a instrucción

| Instrucción | Para qué |
|---|---|
| `FROM` | La base de la que se parte |
| `WORKDIR` | La carpeta de trabajo dentro de la caja |
| `COPY` | Qué ficheros de fuera entran en la caja |
| `RUN` | Se ejecuta UNA VEZ, al construir la imagen |
| `CMD` | Se ejecuta CADA VEZ que arranca un contenedor |

---

# 🛠️ Ejercicio 1 — Dockerizar vuestro script

Ver `ejercicios/enunciados/01-dockerizar-script.md`

---

# ¿Qué es CI?

Dejar que una máquina compruebe, **sola y automáticamente**, lo que en N2
comprobabais a mano cada vez que os acordabais.

GitHub Actions: un fichero YAML en `.github/workflows/` que GitHub ejecuta
en cada `push` o PR.

---

# 🛠️ Ejercicio 2 — Vuestro primer workflow de GitHub Actions

Ver `ejercicios/enunciados/02-workflow-ci.md`

---

# 🛠️ Ejercicio 3 — Provocar un fallo, arreglarlo, PR en verde

Ver `ejercicios/enunciados/03-arreglar-ci-rojo.md`

Esta es la evidencia de la sesión.

---

# GitOps, un vistazo rápido

Git decide también **qué versión está desplegada en producción** — el repo,
no una persona a mano, es la fuente de la verdad.

*(Hoy no es hands-on — es la semilla para N5)*

---

# Cierre

- Cada pareja enseña su check verde (30 segundos)
- Dudas
- **N4**: vuestra primera API con FastAPI, con arquitectura hexagonal

