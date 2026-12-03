# N2 — Python para datos: pandas, Pydantic, estilo de código

**Duración:** 4 h · **Formador:** Alejandro · **Evidencia:** script en PR (vía fork, ver
`README.md` general)

**Punto de partida asumido:** ya saben abrir una terminal, clonar un repo y ejecutar un comando
(visto en N1). **No** se asume que sepan programar en Python más allá de lo muy básico
(variables, `if`, bucles) — si alguien viene de un perfil no técnico puro, este es su primer
contacto real con "código que hace algo útil con datos".

---

## 0. Para qué sirve esto (10 min) — teoría

> "Antes de que uno de nuestros modelos prediga algo, alguien tiene que asegurarse de que los
> datos que le llegan tienen sentido: que un sensor de presión no venga con la palabra 'error'
> donde debería haber un número, que no falte ningún valor. Eso es lo que hoy vais a aprender a
> construir: el control de calidad de los datos, antes de que lleguen al modelo."

Los datos de hoy están inspirados en un caso real del equipo: `ml37`, un modelo que vigila el
estado de una prensa de vino a partir de sensores de presión, temperatura y vibración. Los
valores del CSV son inventados para el curso, pero los nombres y rangos son los reales
(`material/README.md` tiene el detalle). Mostrar (sin explicar el código todavía) una captura de
un error real de tipo de dato provocando un fallo en producción, para que quede claro que esto no
es un ejercicio académico.

---

## 1. Teoría — tipos de datos y por qué validar (20 min)

- Repaso relámpago de tipos en Python: `str`, `int`, `float`, `bool`, `None` — y por qué un CSV,
  que es texto plano, no sabe distinguir "estos son números" de "esto es texto": todo son
  cadenas de texto hasta que alguien las interpreta.
- Qué es "validar": comprobar que un dato cumple lo que esperamos (tipo, rango, formato) ANTES de
  usarlo, en vez de descubrir el problema cuando ya ha roto algo tres pasos más adelante.
- Idea clave para quedarse: "un programa que falla rápido y con un mensaje claro es mejor que uno
  que sigue adelante con datos corruptos y falla en otro sitio, de forma rara, mucho después."

---

## 2. Demo en vivo (20 min)

En vivo, el formador:

1. Define un modelo Pydantic simple (deliberadamente mínimo — nada de configuración avanzada
   todavía):

   ```python
   from pydantic import BaseModel

   class Lectura(BaseModel):
       cycle_id: str
       t: float
       ps1: float
       ts1: float
       vs1: float
   ```

2. Carga el CSV de ejemplo (`ejercicios/datos/lecturas_sensores.csv`) **con `dtype=str`** en
   `pd.read_csv` — explicar por qué: si se deja que pandas adivine los tipos él solo, un campo
   vacío se convierte en `NaN`, y un valor de texto mezclado con números puede hacer cosas raras
   al tipo de toda la columna. Dejar que Pydantic haga la conversión de tipos, no pandas, da un
   comportamiento más predecible.
3. Intenta validar las 12 filas una a una, parándose en las 2 que fallan, leyendo el
   `ValidationError` completo en voz alta para perder el miedo a los tracebacks largos:
   - fila con `ps1="error_sensor"` → Pydantic la rechaza solo, sin configuración extra: "no es un
     número válido".
   - fila con `ts1` vacío → **aquí viene el gotcha, que SÍ merece explicarse despacio**:
     Pydantic la acepta como válida, con un `NaN` dentro (`NaN` es, técnicamente, un `float`).
     Pedir al grupo que adivine qué va a pasar antes de ejecutarlo, y luego mostrarlo. Lección:
     "que un campo pase el tipo no significa que tenga un valor de verdad — hay que comprobarlo
     aparte, a mano, con `math.isnan(...)`." Esto se resuelve en el ejercicio 1 con una
     comprobación explícita después de construir el objeto, no metiendo más configuración
     dentro del modelo Pydantic.

---

## 3. Ejercicio 1 — validar un CSV sucio (30 min) · dificultad: baja

Ver enunciado: [`ejercicios/enunciados/01-validar-csv.md`](ejercicios/enunciados/01-validar-csv.md)

---

## 4. Teoría — pandas básico (15 min)

- Leer un CSV (`pd.read_csv`), ver las primeras filas (`.head()`), seleccionar columnas,
  filtrar filas con una condición.
- `groupby` explicado como "separar en montones según un criterio, y luego hacer una cuenta en
  cada montón por separado" (ej. "la media de presión, un montón por cada ciclo de prensado").
- Por qué recorrer un DataFrame fila a fila con un bucle `for` normalmente es un olor de
  código: pandas ya sabe hacer esa cuenta sobre todas las filas a la vez, más rápido y con menos
  código.

---

## ☕ Descanso (20 min)

Único descanso de la sesión, a mitad de las 4h. Avisar de antemano que es el único, para que no
se alarguen esperando otro más adelante.

---

## 5. Ejercicio 2 — agregación con pandas (40 min) · dificultad: media

Ver enunciado: [`ejercicios/enunciados/02-agregacion-pandas.md`](ejercicios/enunciados/02-agregacion-pandas.md)

---

## 6. Teoría — estilo de código del equipo (10 min)

- Qué es un linter y por qué existe: no es "para que quede bonito", es para que cualquiera del
  equipo pueda leer el código de cualquier otra persona sin fricción.
- `flake8`/`pylint` en el repo: cómo se lanzan, cómo se lee un error típico, por qué el objetivo
  del equipo es 10/10 en vez de "sin errores graves".
- Qué es un test y por qué un PR sin tests cuesta más de revisar (aunque hoy solo escriban 2-3
  muy simples).

---

## 7. Ejercicio 3 — script completo + PR (40 min) · dificultad: alta (es la evidencia)

Ver enunciado: [`ejercicios/enunciados/03-script-completo-pr.md`](ejercicios/enunciados/03-script-completo-pr.md)

---

## 8. Cierre (10 min)

- Revisar en grupo 1-2 PRs ya abiertos (pantalla compartida), señalando qué ha costado más.
- Qué toca en N3: "la próxima sesión vais a aprender a que esto que acabáis de hacer a mano
  (lint, tests) lo compruebe solo una máquina en cuanto abrís el PR."

---

## Checklist de evidencia de la sesión

- [ ] Modelo Pydantic que valida el CSV sucio y distingue filas buenas de malas
- [ ] Agregación con pandas correcta, exportada a CSV
- [ ] Script final pasando flake8/pylint en verde, con tests, PR abierto desde un fork
