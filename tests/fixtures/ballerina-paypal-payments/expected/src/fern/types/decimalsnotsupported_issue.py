

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DecimalsnotsupportedIssue(enum.StrEnum):
    DECIMALS_NOT_SUPPORTED = "DECIMALS_NOT_SUPPORTED"

    def visit(self, decimals_not_supported: typing.Callable[[], T_Result]) -> T_Result:
        if self is DecimalsnotsupportedIssue.DECIMALS_NOT_SUPPORTED:
            return decimals_not_supported()
