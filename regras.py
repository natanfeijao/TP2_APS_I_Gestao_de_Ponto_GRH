"""PADRAO STRATEGY (comportamental): cada tipo de contrato tem sua regra de jornada."""
from abc import ABC, abstractmethod
from datetime import time

from modelos import RegistroPonto, ResultadoDia, StatusDia


def _minutos(t: time) -> int:
    return t.hour * 60 + t.minute


class RegraJornada(ABC):
    """Interface da estrategia."""

    @abstractmethod
    def avaliar(self, registro) -> ResultadoDia:
        ...


class RegraBase(RegraJornada):
    """Implementacao comum; subclasses so definem os parametros da jornada."""

    horario_entrada: time
    carga_diaria_min: int
    tolerancia_min: int

    def avaliar(self, registro: RegistroPonto) -> ResultadoDia:
        if registro is None:
            return ResultadoDia(None, StatusDia.FALTA, -self.carga_diaria_min)

        trabalhado = (_minutos(registro.saida) - _minutos(registro.entrada)
                      - registro.intervalo_min)
        saldo = trabalhado - self.carga_diaria_min

        if trabalhado < self.carga_diaria_min - self.tolerancia_min:
            status = StatusDia.JORNADA_INCOMPLETA
        elif _minutos(registro.entrada) > _minutos(self.horario_entrada) + self.tolerancia_min:
            status = StatusDia.ATRASO
        else:
            status = StatusDia.OK
        return ResultadoDia(registro.data, status, saldo)


class RegraCLT(RegraBase):
    horario_entrada = time(8, 0)
    carga_diaria_min = 8 * 60
    tolerancia_min = 10


class RegraEstagiario(RegraBase):
    horario_entrada = time(9, 0)
    carga_diaria_min = 6 * 60
    tolerancia_min = 15


class RegraMeioPeriodo(RegraBase):
    horario_entrada = time(8, 0)
    carga_diaria_min = 4 * 60
    tolerancia_min = 10
