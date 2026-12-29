

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Error500ErrorCodeZero(enum.StrEnum):
    GENERIC_RECOVERABLE_ERROR = "GenericRecoverableError"
    GENERIC_ERROR = "GenericError"

    def visit(
        self, generic_recoverable_error: typing.Callable[[], T_Result], generic_error: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is Error500ErrorCodeZero.GENERIC_RECOVERABLE_ERROR:
            return generic_recoverable_error()
        if self is Error500ErrorCodeZero.GENERIC_ERROR:
            return generic_error()
