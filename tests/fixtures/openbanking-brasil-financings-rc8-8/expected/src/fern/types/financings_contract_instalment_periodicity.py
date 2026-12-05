

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsContractInstalmentPeriodicity(enum.StrEnum):
    """
    "Informação relativa à periodicidade regular das parcelas. (Vide Enum)
    sem periodicidade regular, semanal, quinzenal, mensal, bimestral, trimestral, semestral, anual"
    """

    SEM_PERIODICIDADE_REGULAR = "SEM_PERIODICIDADE_REGULAR"
    SEMANAL = "SEMANAL"
    QUINZENAL = "QUINZENAL"
    MENSAL = "MENSAL"
    BIMESTRAL = "BIMESTRAL"
    TRIMESTRAL = "TRIMESTRAL"
    SEMESTRAL = "SEMESTRAL"
    ANUAL = "ANUAL"
    OUTROS = "OUTROS"

    def visit(
        self,
        sem_periodicidade_regular: typing.Callable[[], T_Result],
        semanal: typing.Callable[[], T_Result],
        quinzenal: typing.Callable[[], T_Result],
        mensal: typing.Callable[[], T_Result],
        bimestral: typing.Callable[[], T_Result],
        trimestral: typing.Callable[[], T_Result],
        semestral: typing.Callable[[], T_Result],
        anual: typing.Callable[[], T_Result],
        outros: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsContractInstalmentPeriodicity.SEM_PERIODICIDADE_REGULAR:
            return sem_periodicidade_regular()
        if self is FinancingsContractInstalmentPeriodicity.SEMANAL:
            return semanal()
        if self is FinancingsContractInstalmentPeriodicity.QUINZENAL:
            return quinzenal()
        if self is FinancingsContractInstalmentPeriodicity.MENSAL:
            return mensal()
        if self is FinancingsContractInstalmentPeriodicity.BIMESTRAL:
            return bimestral()
        if self is FinancingsContractInstalmentPeriodicity.TRIMESTRAL:
            return trimestral()
        if self is FinancingsContractInstalmentPeriodicity.SEMESTRAL:
            return semestral()
        if self is FinancingsContractInstalmentPeriodicity.ANUAL:
            return anual()
        if self is FinancingsContractInstalmentPeriodicity.OUTROS:
            return outros()
