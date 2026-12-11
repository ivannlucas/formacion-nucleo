"""Adaptador concreto del ValidadorPort, con la misma lógica que N2."""
import math

from pydantic import BaseModel, ValidationError

from domain.ports import ValidadorPort


class Lectura(BaseModel):
    """Una fila validada de sensores (mismo modelo que en N2)."""

    cycle_id: str
    t: float
    ps1: float
    ts1: float
    vs1: float


class ValidadorPydantic(ValidadorPort):
    """Valida con Pydantic y, además, comprueba el NaN a mano (el gotcha de N2)."""

    def validar(self, datos: dict) -> tuple[bool, str | None]:
        try:
            lectura = Lectura(**datos)
        except ValidationError:
            return False, "no es un número válido"
        if any(math.isnan(v) for v in (lectura.ps1, lectura.ts1, lectura.vs1)):
            return False, "falta un valor (NaN)"
        return True, None
