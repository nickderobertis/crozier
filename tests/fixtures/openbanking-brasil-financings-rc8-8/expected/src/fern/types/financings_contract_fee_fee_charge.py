

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsContractFeeFeeCharge(enum.StrEnum):
    """
    "Forma de cobrança relativa a tarifa pactuada no contrato. (Vide Enum)
    - Mínimo
    - Máximo
    - Fixo
    - Percentual"
    """

    MINIMO = "MINIMO"
    MAXIMO = "MAXIMO"
    FIXO = "FIXO"
    PERCENTUAL = "PERCENTUAL"

    def visit(
        self,
        minimo: typing.Callable[[], T_Result],
        maximo: typing.Callable[[], T_Result],
        fixo: typing.Callable[[], T_Result],
        percentual: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsContractFeeFeeCharge.MINIMO:
            return minimo()
        if self is FinancingsContractFeeFeeCharge.MAXIMO:
            return maximo()
        if self is FinancingsContractFeeFeeCharge.FIXO:
            return fixo()
        if self is FinancingsContractFeeFeeCharge.PERCENTUAL:
            return percentual()
