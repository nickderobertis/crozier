

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsInstalmentsTypeContractRemaining(enum.StrEnum):
    """
    Tipo de prazo remanescente do contrato referente à modalidade de crédito informada.
    """

    DIA = "DIA"
    SEMANA = "SEMANA"
    MES = "MES"
    ANO = "ANO"
    SEM_PRAZO_REMANESCENTE = "SEM_PRAZO_REMANESCENTE"

    def visit(
        self,
        dia: typing.Callable[[], T_Result],
        semana: typing.Callable[[], T_Result],
        mes: typing.Callable[[], T_Result],
        ano: typing.Callable[[], T_Result],
        sem_prazo_remanescente: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsInstalmentsTypeContractRemaining.DIA:
            return dia()
        if self is FinancingsInstalmentsTypeContractRemaining.SEMANA:
            return semana()
        if self is FinancingsInstalmentsTypeContractRemaining.MES:
            return mes()
        if self is FinancingsInstalmentsTypeContractRemaining.ANO:
            return ano()
        if self is FinancingsInstalmentsTypeContractRemaining.SEM_PRAZO_REMANESCENTE:
            return sem_prazo_remanescente()
