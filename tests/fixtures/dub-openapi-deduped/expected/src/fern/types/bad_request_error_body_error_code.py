

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BadRequestErrorBodyErrorCode(enum.StrEnum):
    """
    A short code indicating the error code returned.
    """

    BAD_REQUEST = "bad_request"

    def visit(self, bad_request: typing.Callable[[], T_Result]) -> T_Result:
        if self is BadRequestErrorBodyErrorCode.BAD_REQUEST:
            return bad_request()
