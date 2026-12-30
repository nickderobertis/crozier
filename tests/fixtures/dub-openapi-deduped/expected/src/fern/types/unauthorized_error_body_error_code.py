

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UnauthorizedErrorBodyErrorCode(enum.StrEnum):
    """
    A short code indicating the error code returned.
    """

    UNAUTHORIZED = "unauthorized"

    def visit(self, unauthorized: typing.Callable[[], T_Result]) -> T_Result:
        if self is UnauthorizedErrorBodyErrorCode.UNAUTHORIZED:
            return unauthorized()
