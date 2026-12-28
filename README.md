# Projeto `Aluno` em Python

Este repositório apresenta um exemplo de aplicação em Python com uma classe `Aluno` que modela comportamento de registro de notas, cálculo de média e aprovação.

A ideia é demonstrar:
- programação orientada a objetos em Python
- encapsulamento de dados
- separação de responsabilidades (SOLID)
- testes unitários com `pytest`
- uso de injeção de dependências para regras de negócio

## Estrutura do Projeto

```text
./
├── README.md
├── aluno.py
├── avaliacao.py
├── app.py
├── conftest.py
├── pyproject.toml
└── test_aluno.py
```

| Arquivo | Papel no projeto |
| --- | --- |
| `aluno.py` | Modelo de domínio do aluno, valida notas e delega cálculo de média/ aprovação. |
| `avaliacao.py` | Contém abstrações e implementações de cálculo de média e política de aprovação. |
| `app.py` | Demonstração simples de uso da classe `Aluno`. |
| `test_aluno.py` | Conjunto de testes que validam o comportamento da classe `Aluno`. |
| `conftest.py` | Configurações compartilhadas do `pytest`. |
| `pyproject.toml` | Configuração do projeto Python e dependências. |

## Funcionalidades Principais

- Cria aluno com nome e matrícula
- Registra notas entre `0.0` e `10.0`
- Calcula média das notas registradas
- Verifica aprovação com política configurável
- Retorna situação textual: `APROVADO` ou `REPROVADO`
- Protege a lista de notas retornando cópia em vez da lista interna

## SOLID no Projeto

O projeto foi dividido para seguir boas práticas:
- `aluno.py` cuida do estado do aluno e validações básicas
- `avaliacao.py` define responsabilidades de cálculo de média e política de aprovação
- `app.py` monta os componentes e faz a apresentação dos resultados

Dessa forma, a classe `Aluno` não depende diretamente de regras de aprovação fixas e pode ser estendida ou testada com diferentes comportamentos.

## Requisitos

- Python 3.10 ou superior
- `pytest` para executar os testes

## Como Executar

### 1. Instalar dependências

Se você usa `pip`:

```bash
pip install pytest
```

### 2. Executar a aplicação

```bash
python app.py
```

### 3. Executar os testes

```bash
pytest
```

## Exemplo de Saída

```text
[LOG] Iniciando demonstração da classe Aluno.
[LOG] Registrando notas do aluno.
[LOG] Consultando dados do aluno.
[LOG] Nome: Ana Maria
[LOG] Matrícula: CC2026001
[LOG] Notas: [8.5, 7.0, 9.0]
[LOG] Média final: 8.17
[LOG] Aprovado? True
[LOG] Demonstração finalizada.
```

## Estrutura de Testes

O arquivo `test_aluno.py` usa `pytest` e está organizado em grupos que cobrem:
- criação de aluno
- registro de notas
- cálculo de média
- aprovação do aluno
- situação textual

Os testes seguem o padrão:
- Arrange: preparar dados
- Act: executar comportamento
- Assert: verificar resultado

## Extensões Possíveis

Algumas ideias de evolução do projeto:
- usar `logging` em vez de `print`
- adicionar disciplinas ou notas por disciplina
- criar políticas de aprovação alternativas
- implementar regras de arredondamento de média
- suportar importação/exportação de dados

## Observações

O projeto já está preparado para testes e para evolução com novas regras de negócio sem alterar a classe `Aluno` diretamente. A separação de responsabilidade torna o código mais fácil de manter e testar.

---

### Continue na trilha

Este repositório faz parte da trilha **Engenharia de Software**. Veja todas as trilhas no [perfil do Prof. Rodrigo Fernandes dos Santos](https://github.com/rodrygofesantos).
