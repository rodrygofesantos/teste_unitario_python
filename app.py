"""
Módulo app.py

Demonstra o uso da classe Aluno em uma execução simples.
Equivalente ao App.java do projeto original em Java.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from aluno import Aluno
from avaliacao import DefaultApprovalPolicy, DefaultMediaCalculator


def main() -> None:
    print("[LOG] Iniciando demonstração da classe Aluno.")

    media_calculator = DefaultMediaCalculator()
    approval_policy = DefaultApprovalPolicy()
    aluno = Aluno(
        "Ana Maria",
        "CC2026001",
        media_calculator=media_calculator,
        approval_policy=approval_policy,
    )

    print("[LOG] Registrando notas do aluno.")
    aluno.registrar_nota(8.5)
    aluno.registrar_nota(7.0)
    aluno.registrar_nota(9.0)

    print("[LOG] Consultando dados do aluno.")
    print(f"[LOG] Nome: {aluno.nome}")
    print(f"[LOG] Matrícula: {aluno.matricula}")
    print(f"[LOG] Notas: {aluno.notas}")

    media = aluno.calcular_media()
    print(f"[LOG] Média final: {media:.2f}")

    aprovado = aluno.esta_aprovado()
    print(f"[LOG] Aprovado? {aprovado}")

    print("[LOG] Demonstração finalizada.")


if __name__ == "__main__":
    main()
