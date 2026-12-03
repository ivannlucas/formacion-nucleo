# Checklist de requisitos previos — N2

Enviar al menos 3-4 días antes. Asume que el entorno base de N1 (Git, Python, Docker, VS Code)
ya está funcionando — aquí solo se añaden paquetes de Python.

## Previo obligatorio

- [ ] Haber completado N1 con el entorno verificado (git, python, docker funcionando)

## Software / paquetes

- [ ] Crear un entorno virtual de Python para el curso (indicar comando exacto según el sistema,
  p. ej. `python3 -m venv .venv` + activación)
- [ ] Instalar los paquetes del curso:

  ```bash
  pip install pandas pydantic pytest flake8 pylint
  ```

- [ ] Verificar que no da error:

  ```bash
  python3 -c "import pandas, pydantic; print('ok')"
  ```

## Cuentas

- [ ] Cuenta de GitHub con el fork de `formacion-nucleo` ya hecho (si no se hizo en N1, hacerlo
  antes de N2 para no perder tiempo de sesión en explicarlo)

## Nota para el formador

Si alguien no ha hecho el fork a tiempo, reservar 5 min al principio para hacerlo en grupo — no
bloquea el resto de la sesión hasta el ejercicio 3, que es cuando hace falta de verdad.
