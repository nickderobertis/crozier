

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InternalServerErrorBodyErrorCode(enum.StrEnum):
    """
    A short code indicating the error code returned.
    """

    INTERNAL_SERVER_ERROR = "internal_server_error"

    def visit(self, internal_server_error: typing.Callable[[], T_Result]) -> T_Result:
        if self is InternalServerErrorBodyErrorCode.INTERNAL_SERVER_ERROR:
            return internal_server_error()
