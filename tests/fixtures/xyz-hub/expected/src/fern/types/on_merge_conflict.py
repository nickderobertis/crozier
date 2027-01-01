

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OnMergeConflict(enum.StrEnum):
    ERROR = "error"
    RETAIN = "retain"
    REPLACE = "replace"

    def visit(
        self,
        error: typing.Callable[[], T_Result],
        retain: typing.Callable[[], T_Result],
        replace: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OnMergeConflict.ERROR:
            return error()
        if self is OnMergeConflict.RETAIN:
            return retain()
        if self is OnMergeConflict.REPLACE:
            return replace()
