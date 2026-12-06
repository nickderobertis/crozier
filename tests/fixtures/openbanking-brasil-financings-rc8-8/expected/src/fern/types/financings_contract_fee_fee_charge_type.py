

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsContractFeeFeeChargeType(enum.StrEnum):
    """
    Tipo de cobrança para a tarifa pactuada no contrato.
    """

    UNICA = "UNICA"
    POR_PARCELA = "POR_PARCELA"

    def visit(self, unica: typing.Callable[[], T_Result], por_parcela: typing.Callable[[], T_Result]) -> T_Result:
        if self is FinancingsContractFeeFeeChargeType.UNICA:
            return unica()
        if self is FinancingsContractFeeFeeChargeType.POR_PARCELA:
            return por_parcela()
