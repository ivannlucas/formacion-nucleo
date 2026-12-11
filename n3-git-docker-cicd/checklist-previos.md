# Checklist de requisitos previos — N3

Enviar al menos 3-4 días antes. Asume que el entorno base de N1 (Git, Python, Docker, VS Code) y
el fork del repo de N2 ya existen.

## Previo obligatorio

- [ ] Haber completado N1 y N2, con `procesar_lecturas.py` funcionando (o, como mínimo, con el
  entorno de N1 verificado — si no terminasteis N2 del todo no es bloqueante, hay una copia de
  referencia del script)
- [ ] `docker run hello-world` sigue funcionando (verificar de nuevo, por si ha pasado tiempo
  desde N1 y Docker Desktop se ha actualizado o desactivado)

## Cuentas y accesos

- [ ] Fork de `formacion-nucleo` ya existente (de N1/N2)
- [ ] **Activar GitHub Actions en el fork** antes de la sesión: `Settings → Actions → General →
  Allow all actions and reusable workflows`. Es un paso silencioso — si no se hace, no da error,
  simplemente el workflow del ejercicio 2 no se ejecuta nunca.

## Nota para el formador

El punto de activar Actions en el fork es el bloqueo más común y el que menos se nota —
confirmarlo en voz alta al principio de la sesión, no asumir que lo han leído en el envío previo.
