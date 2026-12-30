

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RecordRangeRecordType(enum.StrEnum):
    RECORD = "record"

    def visit(self, record: typing.Callable[[], T_Result]) -> T_Result:
        if self is RecordRangeRecordType.RECORD:
            return record()
