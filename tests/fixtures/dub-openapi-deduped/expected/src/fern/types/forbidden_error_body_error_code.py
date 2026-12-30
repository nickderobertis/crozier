

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ForbiddenErrorBodyErrorCode(enum.StrEnum):
    """
    A short code indicating the error code returned.
    """

    FORBIDDEN = "forbidden"

    def visit(self, forbidden: typing.Callable[[], T_Result]) -> T_Result:
        if self is ForbiddenErrorBodyErrorCode.FORBIDDEN:
            return forbidden()
