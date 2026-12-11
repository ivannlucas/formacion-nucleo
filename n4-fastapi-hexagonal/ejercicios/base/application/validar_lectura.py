"""Caso de uso: validar una lectura, delegando en el puerto inyectado."""
from domain.ports import ValidadorPort


class ValidarLectura:
    """El 'cerebro': no sabe cómo se valida de verdad, solo que hay alguien que sabe."""

    def __init__(self, validador: ValidadorPort):
        self._validador = validador

    def ejecutar(self, datos: dict) -> tuple[bool, str | None]:
        """Ejecuta la validación a través del puerto."""
        return self._validador.validar(datos)
