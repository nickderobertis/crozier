

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsChargeOverParcelChargeType(enum.StrEnum):
    """
    Tipo de encargo pactuado no contrato.
    """

    JUROS_REMUNERATORIOS_POR_ATRASO = "JUROS_REMUNERATORIOS_POR_ATRASO"
    MULTA_ATRASO_PAGAMENTO = "MULTA_ATRASO_PAGAMENTO"
    JUROS_MORA_ATRASO = "JUROS_MORA_ATRASO"
    IOF_CONTRATACAO = "IOF_CONTRATACAO"
    IOF_POR_ATRASO = "IOF_POR_ATRASO"
    SEM_ENCARGO = "SEM_ENCARGO"
    OUTROS = "OUTROS"

    def visit(
        self,
        juros_remuneratorios_por_atraso: typing.Callable[[], T_Result],
        multa_atraso_pagamento: typing.Callable[[], T_Result],
        juros_mora_atraso: typing.Callable[[], T_Result],
        iof_contratacao: typing.Callable[[], T_Result],
        iof_por_atraso: typing.Callable[[], T_Result],
        sem_encargo: typing.Callable[[], T_Result],
        outros: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsChargeOverParcelChargeType.JUROS_REMUNERATORIOS_POR_ATRASO:
            return juros_remuneratorios_por_atraso()
        if self is FinancingsChargeOverParcelChargeType.MULTA_ATRASO_PAGAMENTO:
            return multa_atraso_pagamento()
        if self is FinancingsChargeOverParcelChargeType.JUROS_MORA_ATRASO:
            return juros_mora_atraso()
        if self is FinancingsChargeOverParcelChargeType.IOF_CONTRATACAO:
            return iof_contratacao()
        if self is FinancingsChargeOverParcelChargeType.IOF_POR_ATRASO:
            return iof_por_atraso()
        if self is FinancingsChargeOverParcelChargeType.SEM_ENCARGO:
            return sem_encargo()
        if self is FinancingsChargeOverParcelChargeType.OUTROS:
            return outros()
