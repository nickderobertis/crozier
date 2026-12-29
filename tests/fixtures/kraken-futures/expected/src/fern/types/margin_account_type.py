

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MarginAccountType(enum.StrEnum):
    """
    The type of the account (always marginAccount).
    """

    MARGIN_ACCOUNT = "marginAccount"

    def visit(self, margin_account: typing.Callable[[], T_Result]) -> T_Result:
        if self is MarginAccountType.MARGIN_ACCOUNT:
            return margin_account()
