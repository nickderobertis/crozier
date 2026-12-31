

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InternalAuthorizationErrorError(enum.StrEnum):
    UNAUTHORIZED = "unauthorized"

    def visit(self, unauthorized: typing.Callable[[], T_Result]) -> T_Result:
        if self is InternalAuthorizationErrorError.UNAUTHORIZED:
            return unauthorized()
