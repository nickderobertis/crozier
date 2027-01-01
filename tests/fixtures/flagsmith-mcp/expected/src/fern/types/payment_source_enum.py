

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentSourceEnum(enum.StrEnum):
    """
    * `CHARGEBEE` - CHARGEBEE
    """

    CHARGEBEE = "CHARGEBEE"

    def visit(self, chargebee: typing.Callable[[], T_Result]) -> T_Result:
        if self is PaymentSourceEnum.CHARGEBEE:
            return chargebee()
