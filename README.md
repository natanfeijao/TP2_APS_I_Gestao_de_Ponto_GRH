# Sistema de Gestão de Controle de Ponto - GeRH
Projeto de console em Python 3, sem dependências externas, que faz o fechamento mensal do ponto e mostra quem está **OK** e quem está **PENDENTE.**

# Padrões de projeto aplicados
Strategy (comportamental): cada tipo de contrato (CLT, estagiário, meio período) tem sua própria regra de jornada, sem if/elif no fechamento.
Factory Method (criacional): RegraJornadaFactory escolhe e cria a regra de acordo com o contrato.
Regras de fechamento
Dias úteis: segunda a sexta (feriados não são considerados).
Cada dia é classificado como OK, ATRASO, JORNADA_INCOMPLETA ou FALTA.
O funcionário fica OK se não tiver faltas e no máximo 2 ocorrências (atrasos + jornadas incompletas). Caso contrário, fica PENDENTE.

# Como executar
python main.py
No Windows, se python não funcionar, use py main.py.

# Estrutura
- 'modelos.py:' Funcionario, RegistroPonto e enums
- 'regras.py:' Strategy (RegraJornada, RegraBase, RegraCLT, RegraEstagiario, RegraMeioPeriodo)
- 'fabrica.py:' Factory Method (RegraJornadaFactory)
- 'relatorio.py:' fechamento mensal e relatório
- 'main.py:' dados de exemplo e execução
