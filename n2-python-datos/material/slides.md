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

# N2 — Python para datos
## pandas, Pydantic, estilo de código

Sesión 2 de 5 · 4 horas

---

# ¿Para qué sirve esto?

Antes de que uno de nuestros modelos prediga algo, alguien tiene que
asegurarse de que los **datos tienen sentido**:

- Que un sensor de presión no venga con la palabra "error"
- Que no falte ningún valor

Hoy construís ese control de calidad.

---

# El caso de hoy: `ml37`

Un modelo real del equipo que vigila el estado de una **prensa de vino** a
partir de sensores de presión, temperatura y vibración.

Los datos del curso son inventados, pero los nombres y rangos son reales.

---

# Un CSV no sabe de tipos

Un CSV es texto plano. No distingue "esto es un número" de "esto es texto" —
**todo son cadenas de texto** hasta que alguien las interpreta.

---

# ¿Qué es "validar"?

Comprobar que un dato cumple lo que esperamos (tipo, rango, formato)
**antes** de usarlo.

> Un programa que falla rápido y con un mensaje claro
> es mejor que uno que sigue adelante con datos corruptos
> y falla en otro sitio, de forma rara, mucho después.

---

# 🎥 Demo en vivo

*(sin diapositiva — seguir `guion.md`, bloque 2: modelo Pydantic + el gotcha
del `NaN`)*

---

# 🛠️ Ejercicio 1 — validar lecturas

Ver `ejercicios/enunciados/01-validar-csv.md`

---

# pandas, lo básico

- Leer un CSV: `pd.read_csv(...)`
- Ver las primeras filas: `.head()`
- Seleccionar y filtrar columnas

---

# `groupby`: separar en montones

"Separar las filas en montones según un criterio, y hacer una cuenta en cada
montón por separado."

Ej.: *la media de presión, un montón por cada ciclo de prensado.*

Recorrer fila a fila con un `for` para calcular esto suele ser mala señal —
pandas ya sabe hacerlo sobre todas las filas a la vez.

---

# 🛠️ Ejercicio 2 — agregación con pandas

Ver `ejercicios/enunciados/02-agregacion-pandas.md`

---

# Estilo de código del equipo

- Un **linter** no es "para que quede bonito" — es para que cualquiera del
  equipo pueda leer el código de cualquier otra persona sin fricción
- Objetivo del equipo: **10/10** en pylint, no solo "sin errores graves"
- Un **test** demuestra que el código hace lo que dice que hace

---

# 🛠️ Ejercicio 3 — script completo + PR

Ver `ejercicios/enunciados/03-script-completo-pr.md`

Esta es la evidencia de la sesión.

---

# Cierre

- Revisamos 1-2 PRs en grupo
- Dudas
- **N3**: lo de hoy (lint, tests) lo comprobará una máquina sola, en cuanto
  abráis un PR

