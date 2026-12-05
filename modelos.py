"""Modelos de dominio do sistema de controle de ponto."""
from dataclasses import dataclass, field
from datetime import date, time
from enum import Enum


class TipoContrato(Enum):
    CLT = "CLT"
    ESTAGIARIO = "ESTAGIARIO"
    MEIO_PERIODO = "MEIO_PERIODO"


class StatusDia(Enum):
    OK = "OK"
    ATRASO = "ATRASO"
    JORNADA_INCOMPLETA = "JORNADA_INCOMPLETA"
    FALTA = "FALTA"


@dataclass
class RegistroPonto:
    data: date
    entrada: time
    saida: time
    intervalo_min: int = 0


@dataclass
class ResultadoDia:
    data: date
    status: StatusDia
    saldo_min: int  # minutos trabalhados - carga diaria (negativo = devendo)


@dataclass
class Funcionario:
    id: int
    nome: str
    contrato: TipoContrato
    registros: list = field(default_factory=list)  # composicao: lista de RegistroPonto

    def registrar(self, registro: RegistroPonto) -> None:
        self.registros.append(registro)

    def registro_do_dia(self, data: date):
        for r in self.registros:
            if r.data == data:
                return r
        return None
