"""PADRAO FACTORY METHOD (criacional): escolhe a regra certa para cada contrato."""
from modelos import TipoContrato
from regras import RegraCLT, RegraEstagiario, RegraJornada, RegraMeioPeriodo


class RegraJornadaFactory:
    _regras = {
        TipoContrato.CLT: RegraCLT,
        TipoContrato.ESTAGIARIO: RegraEstagiario,
        TipoContrato.MEIO_PERIODO: RegraMeioPeriodo,
    }

    @classmethod
    def criar(cls, contrato: TipoContrato) -> RegraJornada:
        return cls._regras[contrato]()
