

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleAmountCurrency(enum.StrEnum):
    """
    * USD - Limits the amount of any asset users can transfer based on the USD equivalent of the asset.
    * EUR - Limits the amount of any asset users can transfer based on the EURO equivalent of the asset.
    * NATIVE - Limits the amount of an asset a user can transfer when using a specific asset.
    """

    USD = "USD"
    EUR = "EUR"
    NATIVE = "NATIVE"

    def visit(
        self,
        usd: typing.Callable[[], T_Result],
        eur: typing.Callable[[], T_Result],
        native: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PolicyRuleAmountCurrency.USD:
            return usd()
        if self is PolicyRuleAmountCurrency.EUR:
            return eur()
        if self is PolicyRuleAmountCurrency.NATIVE:
            return native()
