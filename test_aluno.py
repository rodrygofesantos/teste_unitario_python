"""
Módulo test_aluno.py

Valida automaticamente o comportamento da classe Aluno.
Equivalente ao AlunoTest.java do projeto original em Java.

Cada teste segue o padrão Arrange, Act e Assert:
    - Arrange: preparar o cenário.
    - Act: executar o comportamento testado.
    - Assert: verificar o resultado.
"""

import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from aluno import Aluno


@pytest.fixture
def aluno() -> Aluno:
    """
    Fixture que cria um aluno base para ser reutilizado nos testes.
    Equivalente ao @BeforeEach do JUnit.
    """
    return Aluno("Ana Maria", "CC2026001")


class TestCriacaoDeAluno:
    """Testes relacionados à criação de objetos Aluno."""

    def test_cria_aluno_com_nome_e_matricula(self) -> None:
        # Arrange
        nome = "Ana Maria"
        matricula = "CC2026001"

        # Act
        aluno = Aluno(nome, matricula)

        # Assert
        assert aluno.nome == nome
        assert aluno.matricula == matricula

    def test_rejeita_aluno_com_nome_vazio(self) -> None:
        # Arrange
        nome_invalido = ""
        matricula = "CC2026001"

        # Act / Assert
        with pytest.raises(ValueError, match="nome"):
            Aluno(nome_invalido, matricula)

    def test_rejeita_aluno_com_nome_apenas_espacos(self) -> None:
        # Arrange
        nome_invalido = "   "
        matricula = "CC2026001"

        # Act / Assert
        with pytest.raises(ValueError, match="nome"):
            Aluno(nome_invalido, matricula)

    def test_rejeita_aluno_com_matricula_vazia(self) -> None:
        # Arrange
        nome = "Ana Maria"
        matricula_invalida = ""

        # Act / Assert
        with pytest.raises(ValueError, match="matrícula"):
            Aluno(nome, matricula_invalida)


class TestRegistroDeNotas:
    """Testes relacionados ao registro de notas."""

    def test_registra_nota_valida(self, aluno: Aluno) -> None:
        # Arrange: nota dentro do intervalo permitido.
        nota_valida = 8.5

        # Act
        aluno.registrar_nota(nota_valida)

        # Assert: a nota deve constar na lista interna.
        assert nota_valida in aluno.notas

    def test_rejeita_nota_menor_que_zero(self, aluno: Aluno) -> None:
        # Arrange
        nota_invalida = -1.0

        # Act / Assert
        with pytest.raises(ValueError, match="0.0 e 10.0"):
            aluno.registrar_nota(nota_invalida)

    def test_rejeita_nota_maior_que_dez(self, aluno: Aluno) -> None:
        # Arrange
        nota_invalida = 10.1

        # Act / Assert
        with pytest.raises(ValueError, match="0.0 e 10.0"):
            aluno.registrar_nota(nota_invalida)

    def test_aceita_nota_no_limite_inferior(self, aluno: Aluno) -> None:
        # Arrange
        nota_limite = 0.0

        # Act
        aluno.registrar_nota(nota_limite)

        # Assert: o limite inferior deve ser aceito.
        assert nota_limite in aluno.notas

    def test_aceita_nota_no_limite_superior(self, aluno: Aluno) -> None:
        # Arrange
        nota_limite = 10.0

        # Act
        aluno.registrar_nota(nota_limite)

        # Assert: o limite superior deve ser aceito.
        assert nota_limite in aluno.notas

    def test_notas_nao_podem_ser_alteradas_externamente(self, aluno: Aluno) -> None:
        # Arrange
        aluno.registrar_nota(7.0)

        # Act: tentativa de modificar a lista retornada pela propriedade.
        copia = aluno.notas
        copia.append(0.0)

        # Assert: a lista interna não deve ter sido alterada.
        assert len(aluno.notas) == 1


class TestCalculoDeMedia:
    """Testes relacionados ao cálculo de média."""

    def test_calcula_media_corretamente(self, aluno: Aluno) -> None:
        # Arrange: registramos notas conhecidas para que a média seja previsível.
        aluno.registrar_nota(6.0)
        aluno.registrar_nota(8.0)
        aluno.registrar_nota(10.0)

        # Act: chamamos o método que calcula a média do aluno.
        media = aluno.calcular_media()

        # Assert: comparamos a média calculada com o resultado esperado.
        assert media == pytest.approx(8.0)

    def test_media_sem_notas_e_zero(self, aluno: Aluno) -> None:
        # Arrange: aluno sem nenhuma nota registrada.

        # Act
        media = aluno.calcular_media()

        # Assert: a média deve ser 0.0 quando não há notas.
        assert media == 0.0


class TestAprovacao:
    """Testes relacionados à aprovação do aluno."""

    def test_aluno_aprovado_com_media_exatamente_sete(self, aluno: Aluno) -> None:
        # Arrange: média resultante será exatamente 7.0.
        aluno.registrar_nota(7.0)
        aluno.registrar_nota(7.0)

        # Act
        aprovado = aluno.esta_aprovado()

        # Assert: média igual a 7.0 deve resultar em aprovação.
        assert aprovado is True

    def test_aluno_aprovado_com_media_acima_de_sete(self, aluno: Aluno) -> None:
        # Arrange: média resultante será acima de 7.0.
        aluno.registrar_nota(9.0)
        aluno.registrar_nota(10.0)

        # Act
        aprovado = aluno.esta_aprovado()

        # Assert
        assert aprovado is True

    def test_aluno_reprovado_com_media_abaixo_de_sete(self, aluno: Aluno) -> None:
        # Arrange: média resultante será abaixo de 7.0.
        aluno.registrar_nota(4.0)
        aluno.registrar_nota(5.0)

        # Act
        aprovado = aluno.esta_aprovado()

        # Assert
        assert aprovado is False

    def test_aluno_sem_notas_esta_reprovado(self, aluno: Aluno) -> None:
        # Arrange: aluno sem notas possui média 0.0.

        # Act
        aprovado = aluno.esta_aprovado()

        # Assert
        assert aprovado is False


class TestSituacaoTextual:
    """Testes relacionados ao método obter_situacao."""

    def test_situacao_aprovado(self, aluno: Aluno) -> None:
        # Arrange
        aluno.registrar_nota(8.0)
        aluno.registrar_nota(9.0)

        # Act
        situacao = aluno.obter_situacao()

        # Assert
        assert situacao == "APROVADO"

    def test_situacao_reprovado(self, aluno: Aluno) -> None:
        # Arrange
        aluno.registrar_nota(3.0)
        aluno.registrar_nota(4.0)

        # Act
        situacao = aluno.obter_situacao()

        # Assert
        assert situacao == "REPROVADO"
