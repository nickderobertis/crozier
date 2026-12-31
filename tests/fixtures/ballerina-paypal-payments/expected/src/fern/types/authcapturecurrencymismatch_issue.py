

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthcapturecurrencymismatchIssue(enum.StrEnum):
    AUTH_CAPTURE_CURRENCY_MISMATCH = "AUTH_CAPTURE_CURRENCY_MISMATCH"

    def visit(self, auth_capture_currency_mismatch: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthcapturecurrencymismatchIssue.AUTH_CAPTURE_CURRENCY_MISMATCH:
            return auth_capture_currency_mismatch()
