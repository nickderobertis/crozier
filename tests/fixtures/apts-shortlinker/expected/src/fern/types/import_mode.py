

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImportMode(enum.StrEnum):
    """
    Import conflict resolution mode
    """

    SKIP = "skip"
    OVERWRITE = "overwrite"
    ERROR = "error"

    def visit(
        self,
        skip: typing.Callable[[], T_Result],
        overwrite: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImportMode.SKIP:
            return skip()
        if self is ImportMode.OVERWRITE:
            return overwrite()
        if self is ImportMode.ERROR:
            return error()
