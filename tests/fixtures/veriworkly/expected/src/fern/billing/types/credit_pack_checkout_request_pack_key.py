

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreditPackCheckoutRequestPackKey(enum.StrEnum):
    CREDIT_PACK250 = "credit_pack_250"
    CREDIT_PACK500 = "credit_pack_500"

    def visit(
        self, credit_pack250: typing.Callable[[], T_Result], credit_pack500: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CreditPackCheckoutRequestPackKey.CREDIT_PACK250:
            return credit_pack250()
        if self is CreditPackCheckoutRequestPackKey.CREDIT_PACK500:
            return credit_pack500()
