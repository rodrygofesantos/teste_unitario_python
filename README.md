# Classe `Aluno` em Python com Testes Unitários pytest

Material de apoio para a disciplina **Construção e Arquitetura de Sistemas** do curso de **Ciência da Computação**.

Este repositório apresenta um exemplo didático e completo de uma classe Python simples, usando a entidade `Aluno` para introduzir conceitos essenciais de **orientação a objetos**, **encapsulamento**, **regras de negócio**, **logs de execução** e **testes unitários com pytest**.

## 1. Estrutura do Projeto

```text
aluno-pytest/
├── pyproject.toml
├── README.md
├── conftest.py
├── src/
│   ├── aluno.py
│   └── app.py
└── tests/
    └── test_aluno.py
```

| Arquivo | Responsabilidade |
| --- | --- |
| `aluno.py` | Representa o aluno e concentra regras relacionadas a notas e aprovação. |
| `app.py` | Demonstra o uso da classe `Aluno` em uma execução simples. |
| `test_aluno.py` | Valida automaticamente o comportamento da classe `Aluno`. |
| `pyproject.toml` | Configura o projeto e a dependência do pytest. |
| `conftest.py` | Configuração global do pytest. |

## 2. Equivalência Java → Python

| Java | Python |
| --- | --- |
| `private final String nome` | `self._nome` + `@property` somente leitura |
| `new ArrayList<>()` | `list()` |
| `IllegalArgumentException` | `ValueError` |
| `@Test` (JUnit) | função `test_*` (pytest) |
| `@BeforeEach` (JUnit) | `@pytest.fixture` |
| `assertEquals` | `assert` |
| `assertThrows` | `pytest.raises` |
| `System.out.println` | `print()` |

## 3. Modelo Conceitual

```text
Aluno
├── Dados
│   ├── nome        (somente leitura via @property)
│   ├── matricula   (somente leitura via @property)
│   └── notas       (retorna cópia, não a lista interna)
└── Comportamentos
    ├── registrar_nota()
    ├── calcular_media()
    ├── esta_aprovado()
    └── obter_situacao()
```

## 4. Pré-Requisitos

- Python 3.10 ou superior.
- pytest 8.0 ou superior.

Instalação das dependências de desenvolvimento:

```bash
pip install pytest
```

Ou, se o projeto usar `pyproject.toml`:

```bash
pip install -e ".[dev]"
```

## 5. Como Executar

### Executar os testes

```bash
pytest
```

Com saída detalhada:

```bash
pytest -v
```

### Executar a aplicação principal

```bash
python src/app.py
```

### Saída esperada ao executar a aplicação

```text
[LOG] Iniciando demonstração da classe Aluno.
[INFO] Aluno criado: Ana Maria | matrícula: CC2026001
[LOG] Registrando notas do aluno.
[INFO] Nota registrada para Ana Maria: 8.5
[INFO] Nota registrada para Ana Maria: 7.0
[INFO] Nota registrada para Ana Maria: 9.0
[LOG] Consultando dados do aluno.
[LOG] Nome: Ana Maria
[LOG] Matrícula: CC2026001
[LOG] Notas: [8.5, 7.0, 9.0]
[INFO] Média calculada para Ana Maria: 8.166666666666666
[LOG] Média final: 8.166666666666666
[INFO] Situação de Ana Maria: APROVADO
[LOG] Aprovado? True
[LOG] Demonstração finalizada.
```

## 6. Encapsulamento em Python

Em Java, o modificador `private` impede acesso externo aos atributos.

Python não possui `private` nativo, mas adota a convenção de prefixar atributos com `_` para sinalizar uso interno. O acesso controlado é garantido com `@property`:

```python
# Errado: acesso direto ao atributo interno
aluno._notas.append(50.0)

# Correto: passa pela validação do método
aluno.registrar_nota(8.5)

# A propriedade notas retorna uma cópia, não a lista interna
print(aluno.notas)
```

## 7. Testes Unitários com pytest

Os testes estão organizados em classes por tema, seguindo o padrão **Arrange, Act e Assert**.

| Etapa | Significado |
| --- | --- |
| Arrange | Preparar o cenário do teste. |
| Act | Executar o comportamento testado. |
| Assert | Verificar o resultado. |

Exemplo didático:

```python
def test_calcula_media_corretamente(self, aluno: Aluno) -> None:
    # Arrange: registramos notas conhecidas para que a média seja previsível.
    aluno.registrar_nota(6.0)
    aluno.registrar_nota(8.0)
    aluno.registrar_nota(10.0)

    # Act: chamamos o método que calcula a média do aluno.
    media = aluno.calcular_media()

    # Assert: comparamos a média calculada com o resultado esperado.
    assert media == pytest.approx(8.0)
```

O `@pytest.fixture` substitui o `@BeforeEach` do JUnit:

```python
@pytest.fixture
def aluno() -> Aluno:
    return Aluno("Ana Maria", "CC2026001")
```

Testes de exceção usam `pytest.raises` no lugar de `assertThrows`:

```python
def test_rejeita_nota_menor_que_zero(self, aluno: Aluno) -> None:
    with pytest.raises(ValueError, match="0.0 e 10.0"):
        aluno.registrar_nota(-1.0)
```

## 8. Exercícios Propostos

1. Crie um teste para garantir que não seja possível criar um aluno com matrícula apenas de espaços.
2. Verifique que um aluno sem notas possui média `0.0`.
3. Altere a média de aprovação para `6.0` e atualize os testes.
4. Adicione um método `adicionar_disciplina(nome: str)` e escreva testes para ele.
5. Pesquise a biblioteca `logging` do Python e substitua os `print` por chamadas de log adequadas.
