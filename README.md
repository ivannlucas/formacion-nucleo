# Plan formativo del Núcleo

Material para las 5 sesiones del Núcleo del plan formativo de becarios (20 h totales, 4 h por
sesión). Pensado para gente que en muchos casos parte de cero técnico — no se asume que sepan
qué es una terminal, un repo o una API antes de la sesión correspondiente.

Principios de todas las sesiones:

- **Primero el "para qué", luego el "cómo"**. Nada de teoría sin haber explicado antes por qué
  importa.
- **Bloques de teoría cortos** (10-20 min máx.) intercalados con práctica guiada.
- **Mucha más práctica que teoría**. Cada sesión debe generar una evidencia concreta (PR,
  entorno funcionando, CI en verde...).
- **Ejercicios de dificultad progresiva** dentro de cada sesión.
- **Ejemplos simplificados del equipo** (DatagIA, RangerForest) en vez de ejemplos de juguete
  sin relación con el trabajo real.

## Sesiones

| # | Título | Formador | Evidencia |
|---|---|---|---|
| [N1](n1-arquitectura-entorno/) | Arquitectura de los sistemas del equipo y entorno de desarrollo | Iván | Entorno listo + diagrama |
| [N2](n2-python-datos/) | Python para datos: pandas, Pydantic, estilo de código | Alejandro | Script en PR |
| N3 | Git, Docker, CI/CD con GitHub Actions y GitOps | Enrique | CI en verde |
| N4 | API con FastAPI, arquitectura hexagonal e IA asistida | Iván | Endpoint en PR |
| N5 | MLOps con MLflow: registro y despliegue | Enrique | Modelo desplegado + rúbrica |

## Estructura de cada carpeta de sesión

```
nN-tema/
├── guion.md              # guion de las 4h con tiempos (teoría/demo/ejercicio/descanso/cierre)
├── checklist-previos.md  # qué debe tener instalado/con acceso el becario ANTES de la sesión
├── material/             # slides, diagramas, plantillas de apoyo
└── ejercicios/
    └── enunciados/        # lo que ve el becario — esto es TODO lo que hay aquí
```

**Nota sobre soluciones**: las soluciones y las notas del formador **no viven en este repo**.
Una rama no sirve para esconderlas — cualquiera con acceso de lectura al repo puede ver
cualquier rama (`git fetch` + `git branch -a`). Viven en un repo aparte, privado, al que los
becarios no tienen acceso: `formacion-nucleo-soluciones` (mismo esquema de carpetas, una por
sesión). Los becarios entregan su trabajo haciendo **fork** de este repo a su cuenta personal y
abriendo PR desde ahí hacia el repo principal — así tampoco ven el trabajo de los demás antes de
tiempo.

## Estado

Borrador en preparación, aún no subido al repo remoto. Empezando por N1 y N2.
