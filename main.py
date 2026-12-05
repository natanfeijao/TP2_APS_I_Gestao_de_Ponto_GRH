"""Ponto de entrada: monta dados de exemplo (Novembro/2026) e gera o fechamento."""
from datetime import time

from modelos import Funcionario, RegistroPonto, TipoContrato
from relatorio import dias_uteis, fechar_mes, imprimir_relatorio

ANO, MES = 2026, 11

# (entrada, saida, intervalo) padrao por contrato
PADRAO = {
    TipoContrato.CLT: (time(8, 0), time(17, 0), 60),
    TipoContrato.ESTAGIARIO: (time(9, 0), time(16, 0), 60),
    TipoContrato.MEIO_PERIODO: (time(8, 0), time(12, 0), 0),
}


def criar_funcionario(id_, nome, contrato, excecoes=None):
    """excecoes: {dia_do_mes: None (falta) ou (entrada, saida)}"""
    excecoes = excecoes or {}
    f = Funcionario(id_, nome, contrato)
    ent, sai, intervalo = PADRAO[contrato]
    for dia in dias_uteis(ANO, MES):
        if dia.day in excecoes:
            if excecoes[dia.day] is None:
                continue  # faltou: nao ha registro
            ent_d, sai_d = excecoes[dia.day]
            f.registrar(RegistroPonto(dia, ent_d, sai_d, intervalo))
        else:
            f.registrar(RegistroPonto(dia, ent, sai, intervalo))
    return f


def main():
    funcionarios = [
        criar_funcionario(1, "Daniel", TipoContrato.CLT),
        criar_funcionario(2, "Raul", TipoContrato.CLT, {10: None, 11: (time(8, 5), time(17, 5))}),
        criar_funcionario(3, "Luzia", TipoContrato.CLT, {
            3: (time(8, 30), time(17, 30)), 5: (time(8, 40), time(17, 40)),
            9: (time(9, 0), time(18, 0))}),
        criar_funcionario(4, "Diego", TipoContrato.ESTAGIARIO, {17: (time(9, 5), time(16, 0))}),
        criar_funcionario(5, "Elisa", TipoContrato.MEIO_PERIODO, {24: (time(8, 0), time(10, 0))}),
        criar_funcionario(6, "Fabio", TipoContrato.ESTAGIARIO, {4: None, 18: None}),
    ]
    fechamentos = [fechar_mes(f, ANO, MES) for f in funcionarios]
    imprimir_relatorio(fechamentos, ANO, MES)


if __name__ == "__main__":
    main()
