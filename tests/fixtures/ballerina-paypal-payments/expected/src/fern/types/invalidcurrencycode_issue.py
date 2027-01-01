

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InvalidcurrencycodeIssue(enum.StrEnum):
    INVALID_CURRENCY_CODE = "INVALID_CURRENCY_CODE"

    def visit(self, invalid_currency_code: typing.Callable[[], T_Result]) -> T_Result:
        if self is InvalidcurrencycodeIssue.INVALID_CURRENCY_CODE:
            return invalid_currency_code()
