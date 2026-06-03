"""
Módulo aluno.py

Representa um aluno em um sistema acadêmico simples.
Concentra dados e comportamentos relacionados a notas e aprovação.
"""


class Aluno:
    """
    Classe que representa um aluno no contexto acadêmico.

    Atributos internos protegidos:
        _nome (str): Nome completo do aluno.
        _matricula (str): Código de matrícula do aluno.
        _notas (list[float]): Lista de notas registradas.

    Regras de negócio:
        - Nota válida deve estar entre 0.0 e 10.0.
        - Aluno aprovado possui média maior ou igual a 7.0.
    """

    NOTA_MINIMA = 0.0
    NOTA_MAXIMA = 10.0
    MEDIA_PARA_APROVACAO = 7.0

    def __init__(self, nome: str, matricula: str) -> None:
        """
        Cria um aluno em estado válido.

        Args:
            nome: Nome do aluno. Não pode ser vazio.
            matricula: Matrícula do aluno. Não pode ser vazia.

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

        print(f"[INFO] Aluno criado: {self._nome} | matrícula: {self._matricula}")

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
        print(f"[INFO] Nota registrada para {self._nome}: {nota}")

    def calcular_media(self) -> float:
        """
        Calcula e retorna a média das notas registradas.

        Returns:
            Média das notas. Retorna 0.0 se não houver notas registradas.
        """
        if not self._notas:
            return 0.0

        media = sum(self._notas) / len(self._notas)
        print(f"[INFO] Média calculada para {self._nome}: {media:.2f}")
        return media

    def esta_aprovado(self) -> bool:
        """
        Informa se o aluno está aprovado.

        Returns:
            True se a média for maior ou igual a 7.0, False caso contrário.
        """
        aprovado = self.calcular_media() >= self.MEDIA_PARA_APROVACAO
        situacao = "APROVADO" if aprovado else "REPROVADO"
        print(f"[INFO] Situação de {self._nome}: {situacao}")
        return aprovado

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
