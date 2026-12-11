# Checklist de requisitos previos — N4

Enviar al menos 3-4 días antes. Asume que N1, N2 y N3 ya están hechos.

## Previo obligatorio

- [ ] Haber completado N3, con un fork donde el workflow de CI corre en verde (o, como mínimo,
  con Python/Docker de N1 funcionando — si no terminasteis N3 del todo no es bloqueante)
- [ ] Python 3.11+ con `pip` funcionando

## Paquetes a instalar antes de la sesión

```bash
pip install fastapi uvicorn pydantic pandas pytest httpx
```

- [ ] `python3 -c "import fastapi; print(fastapi.__version__)"` funciona sin error

## Cuentas y accesos

- [ ] Fork de `formacion-nucleo` ya existente (de N1/N2/N3)

## Nota para el formador

A diferencia de N3, hoy no hay ningún paso de configuración en GitHub (no hace falta activar
nada) — el bloqueo típico de hoy es de entorno local, no de GitHub: confirmar en voz alta al
principio que todo el mundo puede hacer `import fastapi` sin error antes de empezar la demo.
