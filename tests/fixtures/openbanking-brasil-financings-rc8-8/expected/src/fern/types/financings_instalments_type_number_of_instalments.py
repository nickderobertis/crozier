

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsInstalmentsTypeNumberOfInstalments(enum.StrEnum):
    """
    Tipo de prazo total do contrato referente à modalidade de crédito informada.
    """

    DIA = "DIA"
    SEMANA = "SEMANA"
    MES = "MES"
    ANO = "ANO"
    SEM_PRAZO_TOTAL = "SEM_PRAZO_TOTAL"

    def visit(
        self,
        dia: typing.Callable[[], T_Result],
        semana: typing.Callable[[], T_Result],
        mes: typing.Callable[[], T_Result],
        ano: typing.Callable[[], T_Result],
        sem_prazo_total: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsInstalmentsTypeNumberOfInstalments.DIA:
            return dia()
        if self is FinancingsInstalmentsTypeNumberOfInstalments.SEMANA:
            return semana()
        if self is FinancingsInstalmentsTypeNumberOfInstalments.MES:
            return mes()
        if self is FinancingsInstalmentsTypeNumberOfInstalments.ANO:
            return ano()
        if self is FinancingsInstalmentsTypeNumberOfInstalments.SEM_PRAZO_TOTAL:
            return sem_prazo_total()
