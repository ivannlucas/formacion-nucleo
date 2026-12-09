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
    right: auto;
    bottom: 50px;
    background-image: url('assets/main-es-wh.svg');
    opacity: 1;
  }
  section.title::after { content: none; }
---


<!-- _class: title -->
<!-- _paginate: false -->

# N1 — Arquitectura de los sistemas del equipo
## y entorno de desarrollo

Sesión 1 de 5 · 4 horas

---

# ¿Qué hace el equipo?

Construimos programas que, a partir de **datos de sensores o documentos**,
predicen cosas útiles para empresas del sector agroalimentario.

Ejemplo: *¿va a fallar esta máquina antes de que falle de verdad?*

---

# Hoy NO vais a programar

Hoy vais a:

1. Entender cómo está organizado el trabajo del equipo
2. Dejar vuestro ordenador listo para programar a partir de mañana

---

# Todo esto, con una analogía: un restaurante 🍽️

---

# La terminal

Una ventana donde, en vez de hacer clic, **escribes** lo que quieres que haga
el ordenador y pulsas Enter.

Más lento de aprender que hacer clics — pero mucho más potente.

Es como habla el equipo con los ordenadores donde corre nuestro software.

---

# El repositorio (repo)

Una carpeta de proyecto, pero **con memoria**:

- Guarda todo el historial de cambios
- Permite que varias personas trabajen a la vez sin pisarse

(Cómo se guardan cambios de verdad, lo vemos en N3)

---

# El servicio y la API

| Restaurante | Nuestro sistema |
|---|---|
| La cocina | El servicio (sabe "cocinar": calcular la predicción) |
| La carta | La API (lo que puedes pedir) |
| El camarero | La petición HTTP (lleva el pedido y trae la respuesta) |

---

# El contenedor (Docker)

Una caja que lleva dentro **todo lo necesario** para que un programa funcione
igual en tu ordenador que en el servidor de producción.

Como si la cocina entera viajara con sus fogones.

---

# 🎥 Demo en vivo

*(sin diapositiva — compartir pantalla y seguir `guion.md`, bloque 2)*

---

# Arquitectura hexagonal, en 4 ideas

1. El "cerebro" del programa no sabe de dónde vienen los datos ni a dónde van
2. Para hablar con el exterior usa "enchufes" (puertos) con forma fija
3. Puedes cambiar lo que hay detrás de un enchufe sin tocar el cerebro
4. Esto se llama **arquitectura hexagonal** — así está construido
   `models-integrations-itacly`

---

# 🛠️ Ahora, a practicar

Ejercicios 1, 2 y 3 — ver `ejercicios/enunciados/`

---

# Cierre

- Puesta en común de 2-3 diagramas
- Dudas
- **N2**: vuestro primer código Python de verdad

