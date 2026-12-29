

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConflictErrorBodyName(enum.StrEnum):
    UNKNOWN_ERROR = "UnknownError"

    def visit(self, unknown_error: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConflictErrorBodyName.UNKNOWN_ERROR:
            return unknown_error()
