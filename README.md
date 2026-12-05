# Controle de Ponto - RH

Projeto de console em Python 3 (sem dependências) que fecha o ponto mensal e mostra quem está OK e quem está PENDENTE.

Padrões de projeto: **Strategy** (regras de jornada por contrato) e **Factory Method** (criação da regra).

## Como executar
    python main.py

## Estrutura
- `modelos.py`  - Funcionario, RegistroPonto, enums
- `regras.py`   - Strategy: RegraJornada, RegraBase, RegraCLT, RegraEstagiario, RegraMeioPeriodo
- `fabrica.py`  - Factory Method: RegraJornadaFactory
- `relatorio.py`- Fechamento mensal e relatório
- `main.py`     - Dados de exemplo e execução
