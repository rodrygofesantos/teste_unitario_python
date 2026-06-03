"""
Módulo avaliacao.py

Define abstrações para cálculo de média e política de aprovação.
"""

from __future__ import annotations

from typing import Protocol


class MediaCalculator(Protocol):
    """Protocolo para cálculo de média."""

    def calcular_media(self, notas: list[float]) -> float:
        ...


class ApprovalPolicy(Protocol):
    """Protocolo para políticas de aprovação."""

    def esta_aprovado(self, media: float) -> bool:
        ...


class DefaultMediaCalculator:
    """Implementação padrão de cálculo de média."""

    def calcular_media(self, notas: list[float]) -> float:
        if not notas:
            return 0.0

        return sum(notas) / len(notas)


class DefaultApprovalPolicy:
    """Implementação padrão da política de aprovação."""

    MEDIA_PARA_APROVACAO = 7.0

    def esta_aprovado(self, media: float) -> bool:
        return media >= self.MEDIA_PARA_APROVACAO
