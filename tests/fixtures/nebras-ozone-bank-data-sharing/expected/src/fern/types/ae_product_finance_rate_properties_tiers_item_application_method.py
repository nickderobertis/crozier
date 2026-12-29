

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductFinanceRatePropertiesTiersItemApplicationMethod(enum.StrEnum):
    """
    Specifies whether the tier rate is applied only to the balance within the defined balance band or to the customers entire balance once that tier level is reached.
    """

    PER_TIER = "PerTier"
    WHOLE_BALANCE = "WholeBalance"

    def visit(self, per_tier: typing.Callable[[], T_Result], whole_balance: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeProductFinanceRatePropertiesTiersItemApplicationMethod.PER_TIER:
            return per_tier()
        if self is AeProductFinanceRatePropertiesTiersItemApplicationMethod.WHOLE_BALANCE:
            return whole_balance()
