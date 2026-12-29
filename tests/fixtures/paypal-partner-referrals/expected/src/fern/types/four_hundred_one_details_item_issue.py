

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FourHundredOneDetailsItemIssue(enum.StrEnum):
    AUTHORIZATION_ERROR = "AUTHORIZATION_ERROR"

    def visit(self, authorization_error: typing.Callable[[], T_Result]) -> T_Result:
        if self is FourHundredOneDetailsItemIssue.AUTHORIZATION_ERROR:
            return authorization_error()
