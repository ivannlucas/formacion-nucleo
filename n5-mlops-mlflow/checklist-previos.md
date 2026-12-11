# Checklist de requisitos previos — N5

Enviar al menos 3-4 días antes. Asume que el entorno de N1-N4 ya existe (Git, Python, Docker,
VS Code, y vuestro propio fork con PRs anteriores).

## Previo obligatorio

- [ ] Haber completado N2 y N3, con `procesar_lecturas.py` funcionando (o, como mínimo, con el
  entorno de N1 verificado — si no terminasteis N2/N3 del todo no es bloqueante, hay una copia de
  referencia del script)
- [ ] Instalar los paquetes de hoy ANTES de la sesión (son más pesados que los de N2, mejor no
  descubrirlo en sala):

  ```bash
  pip install mlflow scikit-learn fastapi uvicorn
  ```

- [ ] Verificar que arranca sin error: `python3 -c "import mlflow, sklearn, fastapi, uvicorn"`

## Cuentas y accesos

- No hace falta ninguna cuenta ni acceso nuevo hoy — todo corre en local, en vuestro propio
  ordenador, sin tocar GitHub Actions ni ningún servicio externo.

## Nota para el formador

El bloqueo más probable hoy no es de cuentas, es de instalación: `mlflow` arrastra bastantes
dependencias y puede tardar unos minutos en instalarse en redes lentas. Confirmar en el envío
previo, no asumir que todos lo han hecho al llegar.
