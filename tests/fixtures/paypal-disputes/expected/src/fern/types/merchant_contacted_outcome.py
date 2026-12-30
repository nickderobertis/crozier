

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MerchantContactedOutcome(enum.StrEnum):
    """
    The outcome when the customer has contacted the merchant.
    """

    NO_RESPONSE = "NO_RESPONSE"
    FIXED = "FIXED"
    NOT_FIXED = "NOT_FIXED"

    def visit(
        self,
        no_response: typing.Callable[[], T_Result],
        fixed: typing.Callable[[], T_Result],
        not_fixed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MerchantContactedOutcome.NO_RESPONSE:
            return no_response()
        if self is MerchantContactedOutcome.FIXED:
            return fixed()
        if self is MerchantContactedOutcome.NOT_FIXED:
            return not_fixed()
