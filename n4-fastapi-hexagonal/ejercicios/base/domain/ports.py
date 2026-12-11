"""Puerto (enchufe) que define cómo se valida una lectura, sin decir cómo."""
from abc import ABC, abstractmethod


class ValidadorPort(ABC):
    """Contrato abstracto: valida una lectura y dice si es válida y por qué no, si no lo es."""

    @abstractmethod
    def validar(self, datos: dict) -> tuple[bool, str | None]:
        """Devuelve (es_valida, motivo). motivo es None si es_valida es True."""
