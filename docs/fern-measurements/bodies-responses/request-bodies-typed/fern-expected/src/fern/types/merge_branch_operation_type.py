

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MergeBranchOperationType(enum.StrEnum):
    MERGE = "Merge"

    def visit(self, merge: typing.Callable[[], T_Result]) -> T_Result:
        if self is MergeBranchOperationType.MERGE:
            return merge()
