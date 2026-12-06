

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnumProductType(enum.StrEnum):
    """
    "Tipo da modalidade de crédito contratada, conforme  circular 4.015 e descrição do DOC3040 do SCR). (Vide Enum)
    Financiamentos, Financiamentos rurais  e Financiamentos imobiliários"
    """

    FINANCIAMENTOS = "FINANCIAMENTOS"
    FINANCIAMENTOS_RURAIS = "FINANCIAMENTOS_RURAIS"
    FINANCIAMENTOS_IMOBILIARIOS = "FINANCIAMENTOS_IMOBILIARIOS"

    def visit(
        self,
        financiamentos: typing.Callable[[], T_Result],
        financiamentos_rurais: typing.Callable[[], T_Result],
        financiamentos_imobiliarios: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnumProductType.FINANCIAMENTOS:
            return financiamentos()
        if self is EnumProductType.FINANCIAMENTOS_RURAIS:
            return financiamentos_rurais()
        if self is EnumProductType.FINANCIAMENTOS_IMOBILIARIOS:
            return financiamentos_imobiliarios()
