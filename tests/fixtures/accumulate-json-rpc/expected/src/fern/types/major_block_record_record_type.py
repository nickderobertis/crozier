

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MajorBlockRecordRecordType(enum.StrEnum):
    MAJOR_BLOCK = "majorBlock"

    def visit(self, major_block: typing.Callable[[], T_Result]) -> T_Result:
        if self is MajorBlockRecordRecordType.MAJOR_BLOCK:
            return major_block()
