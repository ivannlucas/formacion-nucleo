---
marp: true
theme: default
paginate: true
---

<!--
Material de apoyo para N2. Formato Marp. Sigue el guion.md — cada diapositiva
lleva entre paréntesis a qué bloque corresponde. Los bloques de demo y
ejercicio se hacen en vivo (terminal/editor compartido), no en estas
diapositivas.
-->

# N2 — Python para datos
## pandas, Pydantic, estilo de código

Sesión 2 de 5 · 4 horas

---

<!-- Bloque 0 -->

# ¿Para qué sirve esto?

Antes de que uno de nuestros modelos prediga algo, alguien tiene que
asegurarse de que los **datos tienen sentido**:

- Que un sensor de presión no venga con la palabra "error"
- Que no falte ningún valor

Hoy construís ese control de calidad.

---

<!-- Bloque 0 -->

# El caso de hoy: `ml37`

Un modelo real del equipo que vigila el estado de una **prensa de vino** a
partir de sensores de presión, temperatura y vibración.

Los datos del curso son inventados, pero los nombres y rangos son reales.

---

<!-- Bloque 1 -->

# Un CSV no sabe de tipos

Un CSV es texto plano. No distingue "esto es un número" de "esto es texto" —
**todo son cadenas de texto** hasta que alguien las interpreta.

---

<!-- Bloque 1 -->

# ¿Qué es "validar"?

Comprobar que un dato cumple lo que esperamos (tipo, rango, formato)
**antes** de usarlo.

> Un programa que falla rápido y con un mensaje claro
> es mejor que uno que sigue adelante con datos corruptos
> y falla en otro sitio, de forma rara, mucho después.

---

<!-- Bloque 2: demo en vivo, sin slide -->

# 🎥 Demo en vivo

*(sin diapositiva — seguir `guion.md`, bloque 2: modelo Pydantic + el gotcha
del `NaN`)*

---

<!-- Bloque 3: ejercicio 1, sin contenido propio -->

# 🛠️ Ejercicio 1 — validar lecturas

Ver `ejercicios/enunciados/01-validar-csv.md`

---

<!-- Bloque 4 -->

# pandas, lo básico

- Leer un CSV: `pd.read_csv(...)`
- Ver las primeras filas: `.head()`
- Seleccionar y filtrar columnas

---

<!-- Bloque 4 -->

# `groupby`: separar en montones

"Separar las filas en montones según un criterio, y hacer una cuenta en cada
montón por separado."

Ej.: *la media de presión, un montón por cada ciclo de prensado.*

Recorrer fila a fila con un `for` para calcular esto suele ser mala señal —
pandas ya sabe hacerlo sobre todas las filas a la vez.

---

<!-- Bloque 5: ejercicio 2, sin contenido propio -->

# 🛠️ Ejercicio 2 — agregación con pandas

Ver `ejercicios/enunciados/02-agregacion-pandas.md`

---

<!-- Bloque 6 -->

# Estilo de código del equipo

- Un **linter** no es "para que quede bonito" — es para que cualquiera del
  equipo pueda leer el código de cualquier otra persona sin fricción
- Objetivo del equipo: **10/10** en pylint, no solo "sin errores graves"
- Un **test** demuestra que el código hace lo que dice que hace

---

<!-- Bloque 7: ejercicio 3, sin contenido propio -->

# 🛠️ Ejercicio 3 — script completo + PR

Ver `ejercicios/enunciados/03-script-completo-pr.md`

Esta es la evidencia de la sesión.

---

<!-- Bloque 8 -->

# Cierre

- Revisamos 1-2 PRs en grupo
- Dudas
- **N3**: lo de hoy (lint, tests) lo comprobará una máquina sola, en cuanto
  abráis un PR
