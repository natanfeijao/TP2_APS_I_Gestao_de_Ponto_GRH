"""Fechamento mensal: usa a Factory para obter a Strategy e avalia cada dia util."""
import calendar
from dataclasses import dataclass
from datetime import date

from fabrica import RegraJornadaFactory
from modelos import Funcionario, StatusDia

MAX_OCORRENCIAS = 2  # atrasos + jornadas incompletas tolerados no mes


@dataclass
class FechamentoMes:
    funcionario: Funcionario
    ok: int
    atrasos: int
    incompletas: int
    faltas: int
    saldo_min: int

    @property
    def aprovado(self) -> bool:
        return self.faltas == 0 and (self.atrasos + self.incompletas) <= MAX_OCORRENCIAS


def dias_uteis(ano: int, mes: int):
    total = calendar.monthrange(ano, mes)[1]
    for d in range(1, total + 1):
        dia = date(ano, mes, d)
        if dia.weekday() < 5:  # segunda a sexta
            yield dia


def fechar_mes(func: Funcionario, ano: int, mes: int) -> FechamentoMes:
    regra = RegraJornadaFactory.criar(func.contrato)  # Factory -> Strategy
    cont = {s: 0 for s in StatusDia}
    saldo = 0
    for dia in dias_uteis(ano, mes):
        resultado = regra.avaliar(func.registro_do_dia(dia))
        cont[resultado.status] += 1
        saldo += resultado.saldo_min
    return FechamentoMes(func, cont[StatusDia.OK], cont[StatusDia.ATRASO],
                         cont[StatusDia.JORNADA_INCOMPLETA], cont[StatusDia.FALTA], saldo)


def imprimir_relatorio(fechamentos, ano: int, mes: int) -> None:
    print(f"\n=== FECHAMENTO DE PONTO {mes:02d}/{ano} ===")
    print(f"{'Funcionario':<14}{'Contrato':<14}{'OK':>3}{'Atr':>5}{'Inc':>5}{'Flt':>5}{'Saldo(h)':>10}  Situacao")
    print("-" * 75)
    for f in fechamentos:
        sit = "OK" if f.aprovado else "PENDENTE"
        h, m = divmod(abs(f.saldo_min), 60)
        saldo = f"{'-' if f.saldo_min < 0 else '+'}{h}h{m:02d}"
        print(f"{f.funcionario.nome:<14}{f.funcionario.contrato.value:<14}"
              f"{f.ok:>3}{f.atrasos:>5}{f.incompletas:>5}{f.faltas:>5}{saldo:>10}  {sit}")
    print("-" * 75)
    pend = [f.funcionario.nome for f in fechamentos if not f.aprovado]
    print("Pendentes para o RH:", ", ".join(pend) if pend else "nenhum")
