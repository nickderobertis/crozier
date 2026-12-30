

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MinorBlockRecordRecordType(enum.StrEnum):
    MINOR_BLOCK = "minorBlock"

    def visit(self, minor_block: typing.Callable[[], T_Result]) -> T_Result:
        if self is MinorBlockRecordRecordType.MINOR_BLOCK:
            return minor_block()
