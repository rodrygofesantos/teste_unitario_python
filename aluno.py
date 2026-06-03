"""
Módulo aluno.py

Representa um aluno em um sistema acadêmico simples.
Concentra dados e comportamentos relacionados a notas.
"""

from __future__ import annotations

from avaliacao import ApprovalPolicy, DefaultApprovalPolicy, DefaultMediaCalculator, MediaCalculator


class Aluno:
    """
    Classe que representa um aluno no contexto acadêmico.

    Atributos internos protegidos:
        _nome (str): Nome completo do aluno.
        _matricula (str): Código de matrícula do aluno.
        _notas (list[float]): Lista de notas registradas.
        _media_calculator (MediaCalculator): Estratégia de cálculo da média.
        _approval_policy (ApprovalPolicy): Estratégia de aprovação.
    """

    NOTA_MINIMA = 0.0
    NOTA_MAXIMA = 10.0

    def __init__(
        self,
        nome: str,
        matricula: str,
        media_calculator: MediaCalculator | None = None,
        approval_policy: ApprovalPolicy | None = None,
    ) -> None:
        """
        Cria um aluno em estado válido.

        Args:
            nome: Nome do aluno. Não pode ser vazio.
            matricula: Matrícula do aluno. Não pode ser vazia.
            media_calculator: Estratégia para calcular a média.
            approval_policy: Estratégia para decidir aprovação.

        Raises:
            ValueError: Se o nome ou a matrícula estiverem vazios.
        """
        if self._texto_esta_vazio(nome):
            raise ValueError("O nome do aluno é obrigatório.")

        if self._texto_esta_vazio(matricula):
            raise ValueError("A matrícula do aluno é obrigatória.")

        self._nome = nome.strip()
        self._matricula = matricula.strip()
        self._notas: list[float] = []
        self._media_calculator = media_calculator or DefaultMediaCalculator()
        self._approval_policy = approval_policy or DefaultApprovalPolicy()

    @property
    def nome(self) -> str:
        """Retorna o nome do aluno (somente leitura)."""
        return self._nome

    @property
    def matricula(self) -> str:
        """Retorna a matrícula do aluno (somente leitura)."""
        return self._matricula

    @property
    def notas(self) -> list[float]:
        """Retorna uma cópia da lista de notas (somente leitura)."""
        return list(self._notas)

    def registrar_nota(self, nota: float) -> None:
        """
        Registra uma nota válida para o aluno.

        Args:
            nota: Valor da nota. Deve estar entre 0.0 e 10.0.

        Raises:
            ValueError: Se a nota estiver fora do intervalo permitido.
        """
        if nota < self.NOTA_MINIMA or nota > self.NOTA_MAXIMA:
            raise ValueError("A nota deve estar entre 0.0 e 10.0.")

        self._notas.append(nota)

    def calcular_media(self) -> float:
        """
        Calcula e retorna a média das notas registradas.

        Returns:
            Média das notas. Retorna 0.0 se não houver notas registradas.
        """
        return self._media_calculator.calcular_media(self._notas)

    def esta_aprovado(self) -> bool:
        """
        Informa se o aluno está aprovado usando a política de aprovação.

        Returns:
            True se a média atender à política, False caso contrário.
        """
        media = self.calcular_media()
        return self._approval_policy.esta_aprovado(media)

    def obter_situacao(self) -> str:
        """
        Retorna a situação do aluno como texto.

        Returns:
            'APROVADO' ou 'REPROVADO'.
        """
        return "APROVADO" if self.esta_aprovado() else "REPROVADO"

    @staticmethod
    def _texto_esta_vazio(texto: str) -> bool:
        """
        Verifica se um texto é None ou está vazio após remover espaços.

        Args:
            texto: Texto a ser verificado.

        Returns:
            True se o texto for inválido, False caso contrário.
        """
        return texto is None or texto.strip() == ""
