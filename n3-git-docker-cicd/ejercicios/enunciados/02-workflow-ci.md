# Ejercicio 2 — Vuestro primer workflow de GitHub Actions (40 min, dificultad media)

## Objetivo

Que GitHub ejecute solo, en cada `push`, los mismos 3 comandos que comprobabais a mano en N2
(`flake8`, `pylint`, `pytest`) sobre vuestro `procesar_lecturas.py`.

## Antes de nada: activad las Actions en vuestro fork

Los forks de GitHub traen las Actions **desactivadas por defecto**. Id a vuestro fork en
GitHub → `Settings` → `Actions` → `General` → marcad "Allow all actions and reusable workflows".
Si no hacéis esto antes, el workflow del paso siguiente no se ejecutará y parecerá que no ha
pasado nada.

## Pasos

1. En vuestro fork, creá la carpeta `.github/workflows/` (si no existe) dentro de
   `n3-git-docker-cicd/` y, dentro, un fichero `ci.yml`:

   ```yaml
   name: CI

   on:
     push:
     pull_request:

   jobs:
     lint-and-test:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - uses: actions/setup-python@v5
           with:
             python-version: "3.11"
         - name: Instalar dependencias
           run: pip install pandas pydantic pytest flake8 pylint
         - name: flake8
           run: flake8 n3-git-docker-cicd/ejercicios/entregas/<vuestro-nombre>/procesar_lecturas.py
         - name: pylint
           run: pylint n3-git-docker-cicd/ejercicios/entregas/<vuestro-nombre>/procesar_lecturas.py
         - name: pytest
           run: pytest n3-git-docker-cicd/ejercicios/entregas/<vuestro-nombre>/
   ```

   Sustituid `<vuestro-nombre>` por la ruta real donde tengáis vuestro script y vuestros tests
   (la misma carpeta que usasteis para el PR de N2).

2. Haced commit del fichero y `git push` a vuestro fork (sin abrir PR todavía).

3. En GitHub, en vuestro fork, id a la pestaña `Actions` — deberíais ver el workflow
   ejecutándose (un círculo amarillo girando, luego verde o rojo).

## Cómo sabéis que habéis terminado

La pestaña `Actions` de vuestro fork muestra una ejecución con un check **verde** para los 3
pasos (`flake8`, `pylint`, `pytest`).

## Si os atascáis

- ¿Activasteis las Actions en el paso previo? Es el bloqueo más común y el más silencioso — no
  da ningún error, simplemente no pasa nada.
- ¿La ruta de los `run:` coincide exactamente con dónde está vuestro fichero en el repo? Un
  error de ruta se ve en el log del job como "No such file or directory".
- Si no tenéis tests de N2 todavía, escribid uno mínimo ahora mismo para poder seguir (p. ej. que
  `cargar_y_validar` sobre `lecturas_sensores.csv` dé 10 válidas y 2 inválidas) — no hace falta
  que sea el definitivo del ejercicio 3 de N2.
