

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KeyManagerInfoTokenType(enum.StrEnum):
    """
    The type of the tokens to be used (exchanged or without exchanged). Accepted values are EXCHANGED, DIRECT and BOTH.
    """

    EXCHANGED = "EXCHANGED"
    DIRECT = "DIRECT"
    BOTH = "BOTH"

    def visit(
        self,
        exchanged: typing.Callable[[], T_Result],
        direct: typing.Callable[[], T_Result],
        both: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KeyManagerInfoTokenType.EXCHANGED:
            return exchanged()
        if self is KeyManagerInfoTokenType.DIRECT:
            return direct()
        if self is KeyManagerInfoTokenType.BOTH:
            return both()
