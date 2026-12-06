

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsContractInterestRateTaxType(enum.StrEnum):
    """
    "Tipo de Taxa (vide  Enum)
    - NOMINAL (taxa nominal é uma taxa de juros em que a unidade referencial não coincide com a unidade de tempo da capitalização. Ela é sempre fornecida em termos anuais, e seus períodos de capitalização podem ser diários, mensais, trimestrais ou semestrais. p.ex. Uma taxa de 12% ao ano com capitalização mensal)
    - EFETIVA (É a taxa de juros em que a unidade referencial coincide com a unidade de tempo da capitalização. Como as unidades de medida de tempo da taxa de juros e dos períodos de capitalização são iguais, usa-se exemplos simples como 1% ao mês, 60% ao ano)"
    """

    NOMINAL = "NOMINAL"
    EFETIVA = "EFETIVA"

    def visit(self, nominal: typing.Callable[[], T_Result], efetiva: typing.Callable[[], T_Result]) -> T_Result:
        if self is FinancingsContractInterestRateTaxType.NOMINAL:
            return nominal()
        if self is FinancingsContractInterestRateTaxType.EFETIVA:
            return efetiva()
