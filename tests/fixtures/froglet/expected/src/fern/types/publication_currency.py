

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationCurrency(enum.StrEnum):
    """
    Whole-unit currency: `sat` means satoshis and `usd` means US cents.
    """

    SAT = "sat"
    USD = "usd"

    def visit(self, sat: typing.Callable[[], T_Result], usd: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicationCurrency.SAT:
            return sat()
        if self is PublicationCurrency.USD:
            return usd()
